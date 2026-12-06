#!/usr/bin/env python3
"""One bare model call for the paper loop, with no coding-agent harness around it.

A system prompt (the brief) plus files joined into ONE user message, one streamed
response written to --out, and one line per call appended to a cost log. Use it
for language reviews and critiques by a model from another vendor, and for full
rewrites when you want the writer to see only the brief and the files.

Keys come only from the environment (ANTHROPIC_API_KEY, OPENAI_API_KEY) and are
never printed. A refusal stops the run: there is deliberately no fallback to
another model, so a review always comes from the model you asked for. A refused,
truncated, incomplete or empty response never overwrites --out: whatever text
came back goes to <out>.incomplete, the usage is still logged, and the script
exits with status 1.

  python3 tools/llm_call.py anthropic --model <id> --effort max \
      --system drafts/<date>/BRIEF.md --file structure.md --file style/style-guide.md \
      --out drafts/<date>/paper.md --label "full rewrite <date>"
  python3 tools/llm_call.py openai --model <id> --effort high \
      --system style/language-reviews/<date>/brief.md \
      --file style/language-reviews/<date>/draft.md \
      --file style/language-reviews/<date>/record.md \
      --out style/language-reviews/<date>/review.md --label "language review <date>"
  python3 tools/llm_call.py check   # which keys are set

Prices are USD per million tokens (input, output). Set both --price-in and
--price-out, or edit PRICES below; with no price the log says "unknown". The log
is an estimate, not a bill: cached input is counted at the full input price.
Each --file must be a file (list a folder's files one by one); it is labelled
with the path exactly as given.

Needs: pip install anthropic openai
"""
import argparse
import datetime
import os
import pathlib
import sys

PRICES = {
    # "model-id": (input, output),
}


def build_user(files):
    parts = []
    for f in files:
        p = pathlib.Path(f)
        parts.append(f'<file path="{f}">\n{p.read_text()}\n</file>')
    return "\n\n".join(parts)


def price_for(a, model):
    if (a.price_in is None) != (a.price_out is None):
        sys.exit("give both --price-in and --price-out, or neither")
    if a.price_in is not None:
        return a.price_in, a.price_out
    return PRICES.get(a.model) or PRICES.get(model)


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def log(a, provider, model, tin, tout, notes):
    price = price_for(a, model)
    cost = None if price is None else tin / 1e6 * price[0] + tout / 1e6 * price[1]
    shown = "unknown" if cost is None else f"{cost:.4f}"
    path = pathlib.Path(a.log)
    new = not path.exists()
    with path.open("a") as fh:
        if new:
            fh.write(
                "# API cost log\n\n"
                "| UTC time | provider | model | effort | label | input tok | output tok "
                "| notes | est. USD | output |\n"
                "|---|---|---|---|---|---|---|---|---|---|\n"
            )
        ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
        fh.write(
            f"| {ts} | {provider} | {cell(model)} | {cell(a.effort)} | {cell(a.label)} | {tin} "
            f"| {tout} | {cell(notes)} | {shown} | {cell(a.out)} |\n"
        )
    total = 0.0
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 10:
            try:
                total += float(cells[9])
            except ValueError:
                pass
    est = shown if cost is None else f"${shown}"
    print(f"[{model}] in={tin} out={tout} est={est} (known log total ${total:.2f})",
          file=sys.stderr)


def finish(a, text, ok, reason):
    out = pathlib.Path(a.out)
    if ok and text.strip():
        out.write_text(text)
        return
    pathlib.Path(f"{a.out}.incomplete").write_text(text)
    sys.exit(f"not written to {out}: {reason or 'empty response'} (partial text in {out}.incomplete)")


def run_anthropic(a):
    import anthropic

    client = anthropic.Anthropic(timeout=3600, max_retries=2)
    # Effort sets thinking depth; models that always think need no thinking parameter.
    with client.messages.stream(
        model=a.model,
        max_tokens=a.max_tokens,
        system=pathlib.Path(a.system).read_text(),
        messages=[{"role": "user", "content": build_user(a.file)}],
        output_config={"effort": a.effort},
    ) as stream:
        msg = stream.get_final_message()
    text = "".join(b.text for b in msg.content if b.type == "text")
    u = msg.usage
    tin = (u.input_tokens + (u.cache_creation_input_tokens or 0)
           + (u.cache_read_input_tokens or 0))
    log(a, "anthropic", msg.model, tin, u.output_tokens, f"stop={msg.stop_reason}")
    if msg.stop_reason == "refusal":
        finish(a, text, False, f"refusal: {getattr(msg, 'stop_details', None)}")
    finish(a, text, msg.stop_reason == "end_turn", f"stop_reason={msg.stop_reason}")


def run_openai(a):
    from openai import OpenAI

    client = OpenAI(timeout=3600, max_retries=2)
    with client.responses.stream(
        model=a.model,
        instructions=pathlib.Path(a.system).read_text(),
        input=build_user(a.file),
        reasoning={"effort": a.effort},
        max_output_tokens=a.max_tokens,
    ) as stream:
        for _ in stream:
            pass
        final = stream.get_final_response()
    u = final.usage
    details = getattr(u, "output_tokens_details", None)
    reasoning = getattr(details, "reasoning_tokens", 0) or 0
    log(a, "openai", final.model, u.input_tokens, u.output_tokens,
        f"status={final.status}; reasoning={reasoning}")
    refused = any(getattr(c, "type", "") == "refusal"
                  for item in final.output for c in (getattr(item, "content", None) or []))
    finish(a, final.output_text or "", final.status == "completed" and not refused,
           "refusal" if refused else f"status={final.status}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, effort, max_tokens in (("anthropic", "max", 128000), ("openai", "high", 100000)):
        p = sub.add_parser(name)
        p.add_argument("--model", required=True)
        p.add_argument("--effort", default=effort)
        p.add_argument("--system", required=True, help="the brief, sent as the instruction")
        p.add_argument("--file", action="append", default=[], help="attached in full; repeat")
        p.add_argument("--out", required=True)
        p.add_argument("--label", default="")
        p.add_argument("--max-tokens", type=int, default=max_tokens)
        p.add_argument("--price-in", type=float)
        p.add_argument("--price-out", type=float)
        p.add_argument("--log", default="api-cost-log.md")
    sub.add_parser("check")
    a = ap.parse_args()
    if a.cmd != "check":
        price_for(a, a.model)  # fail on a half-given price before any paid call
        for f in a.file:
            if not pathlib.Path(f).is_file():
                sys.exit(f"not a file: {f}")
        pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(a.log).parent.mkdir(parents=True, exist_ok=True)
    if a.cmd == "check":
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY"):
            print(f"{k}: {'set' if os.environ.get(k) else 'NOT set'}")
    elif a.cmd == "anthropic":
        run_anthropic(a)
    else:
        run_openai(a)


if __name__ == "__main__":
    main()

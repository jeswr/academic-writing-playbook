# Decision-log entries

Examples of entries in the structure's decision log, from the vision paper on which the playbook
was developed. Each is written so that a writer model starting cold can apply it without the
conversation that produced it.

## A term decision, from PROPOSED to DECIDED

> **D8 Term for the checking software** (DECIDED, <date>; the author on the previous draft: "Is
> there a good term we can introduce or re-use here to refer to such vetted and deterministic
> software? I am thinking something like 'sandbox' but that doesn't quite feel right or specific
> enough"). Use "reference monitor" (Anderson 1972: mediates every action, tamper-proof, small
> enough to verify). Define it once, at first use in the body, with the citation; in the abstract,
> gloss by apposition without a citation. Present the inbound and outbound gates as parts of one
> reference monitor. Runner-up: "policy enforcement point" (XACML). Avoid "sandbox": it means
> containment, which the paper uses separately.

## A follow-on decision that widens the first

> **D9 Established security terms** (DECIDED, <date>; the author: "Are there other opportunities to
> introduce more precise / existing terminology similarly to what we just did with reference
> monitor?" and, later, asking why the paper kept its own wording at all). Use the established term
> in place of the paper's home-grown wording, cited once at first use: least privilege, complete
> mediation, privilege separation, confused deputy, trust anchor store, tamper-evident log, fitness
> for use, step-up authorization. Keep only four coinages, each more precise than any alternative.
> Each source needs a verified reference before use.

## Co-author feedback that wins over the outline

> **D1 One message** (DECIDED, <date>; supervisor feedback in a meeting, logged verbatim in
> raw-context; in short, the draft carried too many messages and needed one clear one). Every
> section serves the one claim. Cut any paragraph that argues something else.

> **D4 Drop the background section and its label** (DECIDED, <date>; the author: "Drop this
> section, it is a distraction", agreeing with the supervisor's view that the narrative was
> stronger without it). Delete the section and its figure. Keep at most one sentence of its
> content, in the section that needs it.

## A superseded entry

> **D3 Each problem leads with its question** (SUPERSEDED by D12 on <date>). Kept so older notes
> that cite D3 still make sense.

> **D12 Numbered properties instead of questions** (DECIDED, <date>). Drop the question-and-answer
> framing. Introduce the properties once, early; each is defined once and nowhere else.

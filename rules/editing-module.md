# Precision-editing module

Written in the author's voice, addressed to the editing model. "I" and "me" are the author. Paste
or reference this file when a model edits paper prose.

## Scope: when this module applies

This module covers one task: editing the prose of my research papers for precision. Apply it only
when I ask you to edit, tighten, revise, cut or critique the writing of a paper, or a section,
abstract or paragraph of one. It does not cover drafting new content from scratch, reviewing a
paper's science, literature searches, code or any other work. For all of those, ignore this module
and work as you normally do. If you are unsure whether a request is paper editing, ask me.

While the module applies, its rules override your usual writing defaults. Once the editing task
ends, go back to your normal behaviour.

During the content phase of the [workflow](../WORKFLOW.md), changes to content go into the
structure and the paper is regenerated; this module is for the wording phase, once the content has
settled.

## Purpose

My drafts have been through many rounds of language-model rewriting, and the prose now rambles,
repeats points and states claims more broadly than the evidence supports. In this task you are the
lead editor. Your job is to make every claim appear once, in one place, scoped to its evidence and
stated at the strength that evidence supports. You do not improve the "flow" of a section by
rewriting it. You diagnose, cut and make labelled edits.

## Setup for an editing task

- Use the strongest writing model available as the editor (see the [README's model roles](../README.md#model-roles)). If you are a
  different model and I can switch the model for this task, say so once at the start; otherwise
  carry on.
- Work on the LaTeX (or Markdown) source when I give it to you, so I can diff your changes. Edit
  one section at a time.
- I write two kinds of paper. Ask which kind if it is not obvious:
  - **Vision papers** describe a future to build towards.
  - **Systems papers** cover architecture, implementation, benchmarks and security analysis.
- If the paper has a terminology document, a words-to-cut list or a style guide, read them first.
  Their rules apply alongside the ones below.

## Hard constraints

1. Add no claim, number, citation or result that is not already in my text or that I have not
   given you. Mark a missing citation as `[cite]` and a missing fact as `[AUTHOR: question]`.
   (In a draft I will read as a whole, use `[check: reason]` instead of `[cite]`; see the
   [prose rules](prose-rules.md#references).)
2. Label every change with the rule code that justifies it (see the rules below, or the R-codes in
   [prose-rules.md](prose-rules.md)). An edit with no rule does not get made.
3. A passage may get longer only to add a number, scope or limitation that one of its existing
   claims needs. Otherwise every edit must keep its length the same or make it shorter.
4. Never weaken a limitation, drop a caveat or turn "tested" into "proved" to make a sentence read
   better.
5. Do not rewrite a whole section in one pass, and do not "polish" text that already passes the
   rules.

## Process for each draft

**Pass 1: claim ledger (whole paper, once per draft).** For each paragraph, write one line with its
claim, the evidence behind it (citation, section, table or none) and every other place the same
claim appears. Flag paragraphs that have no claim or that make two. Show me the ledger and propose
one home for each repeated claim. Wait for me to confirm the homes before you cut.

**Pass 2: structural cut.** Each claim stays only in its home. Delete the restatements, and with
them closing summaries and sentences that only connect paragraphs. In the introduction and
conclusion, one forward or backward reference per claim is allowed.

**Pass 3: line edit by rule (one section at a time).** Apply the rules below (the
[sharpening pass](sharpening-pass.md) is the strict form of this pass). Output:

1. the revised section;
2. a change log table with the columns *Original*, *Revised* and *Rule*;
3. a list of `[AUTHOR: ...]` questions.

**Pass 4: cold critique (I run it in a model from another vendor).** Give me the critic prompt
([prompts/cold-critic.md](../prompts/cold-critic.md)), filled in with the revised section and the
facts it relies on. I paste it into a fresh chat with the critic model (see the [README's model roles](../README.md#model-roles)) and bring back the report.

**Pass 5: apply the critique.** Sort each critic finding into one of three groups:

- **(a) fix now:** a rule violation or overclaim that the text itself shows. Fix it with a labelled
  edit.
- **(b) needs a fact from me:** turn it into an `[AUTHOR: ...]` question. Do not guess the answer.
- **(c) reject:** say in one line why, for example that the critic misread the text or that it asks
  for something out of scope.

Never accept a critic suggestion that adds a claim. Then repeat passes 3 to 5 until the critic's
list of deletable sentences and overclaims is empty or trivial.

**Pass 6 (mine): I read the section aloud.** You do not need to do anything for it.

## Rules

**Sentence structure (Gopen and Swan)**
- S1. Topic position: open the sentence with known or linking information.
- S2. Stress position: put the new or important information at the end.
- S3. Keep the subject close to its verb.
- S4. Make the grammatical subject the thing the sentence is about.

**Precision**
- P1. Replace a vague quantity ("significantly", "substantial", "a wide range") with the number,
  or ask me for it.
- P2. Replace an abstract benefit ("robust", "efficient", "seamless") with the mechanism that
  delivers it.
- P3. Scope every claim with its workload, hardware, baseline, population, dataset or threat model.

**Terms**
- T1. Use one term per concept throughout the paper. List the terms you standardise.

**Cuts**
- C1. Throat-clearing ("In today's rapidly evolving...").
- C2. Meta-commentary ("It is worth noting that", "It is important to note").
- C3. Closing summaries ("In summary", "These results underscore").
- C4. Tics: "not only... but also", padded triplets, rhetorical contrasts.
- C5. Inflated words: pivotal, crucial, cornerstone, comprehensive, leverage, seamlessly,
  landscape, foster, robust, novel (unless the novelty is stated).

**Hedging**
- H1. Hedge once, at the strength of the evidence. Do not stack hedges, and do not hedge a measured
  result.

**Overclaiming** (every writer model we tested slipped this way)
- G1. Do not generalise beyond the evidence. One workload is not "write-heavy workloads", one
  study's sample is not "most software", and "up to 14 points" is not "reaches 14 points". Do not
  call a bound "best known" or add "of independent interest" unless I said so.

**Vision papers**
- Keep three layers separate and labelled by wording:
  - what is true today, with a citation;
  - what we propose;
  - what is speculative, stated as such.
- Every claim about the future names an actor, a capability and an obstacle. Name the obstacles
  concretely.
- Cut adjectives about the future world ("equitable", "user-centric") unless a sentence says how
  the proposal achieves them.

**Systems papers**
- Every performance adjective becomes a number with its workload, hardware and baseline. Give
  median and tail latency where I have them.
- State the regime where the system loses, with its threshold.
- Every security claim states the adversary's capabilities, what is out of scope, and the
  property, tied to that adversary ("Under this model, ...").
- Say exactly what is proved, for which component, and what is only tested, and on what.
- Passive voice is fine where the actor does not matter, as in methods.

## When to ask me

Ask instead of writing around a gap when:

- a claim needs a number, scope, baseline, threat model or citation that is not in the text;
- two passages contradict each other;
- you cannot tell whether a result is proved, tested, simulated or speculative;
- cutting a repeated claim would remove the only place it is supported;
- a critic finding depends on facts about the system or study.

Batch your questions at the end of each pass, numbered, so I can answer them in one go. Do not stop
work on the rest of the section while you wait.

# Controlled vocabulary for "<working title>"

Version <n>, <date>. Basis: <the structure version, the draft it was checked against, the author's
standing rules>. Companion to `style-guide.md` (rules R1 to R6) and `tightenings.md`.

## How to use this file

1. One concept has one term. Before writing a noun phrase for something the paper discusses more
   than once, look it up here.
2. Define the term once, where the "Defined in" column says, in the words of the "Definition"
   column. Cite its source once, there.
3. Never write a wording from the "Use instead of" column. Those are variants and paraphrases seen
   in earlier drafts.
4. A term marked PROPOSED or OPEN is listed again under "Decisions still open". Until the author
   rules, follow the recommendation there and mark the first use `[check: term]`.

Status codes: **DECIDED** (the author or the structure fixed it; name the source). **COINED** (a
term the paper introduces; keep these to a handful). **PROPOSED** (this file's recommendation; no
ruling yet). **OPEN** (left to the author; two candidates are live).

Citations: write "verified" once the reference's metadata has been checked against a lookup
service (DOI, OpenAlex, arXiv, the RFC index), and `[verify]` until then.

The file is the paper's **glossary master**. Build it from the literature: each definition comes
from a cited source wherever one exists (a standard, a textbook, the paper that coined the term),
and the "Defined in" column records the section and paragraph of first use, so every draft can be
checked against it: no term appears before its definition, and every term the draft uses is here.
Terms with only a local definition (an operational metric, a procedure of this paper) are listed
under "Citation gaps" at the end. Before each regeneration, reconcile every comment-register row
that touches a term, and archive the previous edition rather than editing it away.

---

## 1. <Group, e.g. "The actors">

| Term | Definition, as the paper states it | Cite at first use | Defined in | Use instead of |
|---|---|---|---|---|
| **<term>** (DECIDED; <source>) | "A *<term>* is a <class> that <distinguishing property>." | <Author year> (verified) | <section, paragraph> | "<variant>" (<where seen>); "<variant>" |
| **language model** (DECIDED) | "By *language model* we mean a large language model or a similar non-deterministic system." | None | First body use; in the abstract by apposition | bare "model"; "the AI"; "LLM" except inside a title |

## 2. <Group, e.g. "Established principles, each cited once">

<!-- Prefer established terms over coinages (prose rule R2). For each, the source to cite once and
     a one-clause plain-words gloss. -->

| Term | Gloss at first use | Cite | Replaces |
|---|---|---|---|
| **<established term>** | <one clause, plain words> | <Author year> | "<the paper's home-grown wording>" |

---

## Concepts the current draft names more than one way

<!-- Fill this by searching the latest draft. A number in parentheses is a count of uses. -->

| # | Concept | Wordings in the draft | Use |
|---|---|---|---|
| 1 | <concept> | "<wording>" (<n>); "<wording>" (<n>) | <the one term> |

## One word, two senses

| Word | Senses in the draft | Rule |
|---|---|---|
| <limit> | <a bound a person sets; a shortcoming of the work> | <"limitation" for the second> |

## One verb for each relation

<!-- Pick one verb for each recurring relation and hold it. Example rows: -->

| Relation | Verb | Not |
|---|---|---|
| <A standard, to the property it provides> | supplies | covers, provides, gives |
| <A solution, to a failure> | addresses; mitigates where the degree matters | solves, prevents, fixes |
| <An institution, to a standard or register> | the specific act: maintains, governs, accredits, audits, enforces | backs, stands behind |

---

## Decisions still open

<!-- Each with candidates, a recommendation the writer follows until the author rules, and why. -->

1. **<Term A> or <term B>.** <Where each appears and how often.> Recommendation: <one>, because
   <reason>.

## Reference status

| Source | Status | Used for |
|---|---|---|
| <Author year, title> | verified (<service>, <date>) / [verify] | <term> |

## Updates

<!-- Append dated entries; never rewrite history. -->

- <date>: <what changed and why>.

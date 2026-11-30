# <Venue> style guide for "<working title>"

Version <n>, <date>. Basis: the draft of <date>; the structure as of <date>; the author's standing
rules and edits (`raw-context/author-edits.md`); the [prose rules](../rules/prose-rules.md); the
venue's author guidelines (`venue-requirements.md`); and measurements of <N> recent articles from
the venue.

Companion files: `terminology.md` (one concept, one term) and `tightenings.md` (words to cut).

How to use this guide:

1. Before writing, read Section 2 (the rules) and `terminology.md`.
2. Write each section from the structure. The structure decides content and decided terms; this
   guide decides wording.
3. When a section's content is fixed, run the sharpening pass on it, with `tightenings.md` open.
4. Before a draft goes out, run the checklist (Section 5).

The five rules that would change the current draft most:

1. <rule, with the lead case>
2. ...

---

## 1. Evidence

### 1.1 What the venue asks for

<!-- From the live author guidelines. Mark anything taken from a search excerpt "(excerpt)". -->

| Guidance | Current draft |
|---|---|
| <page/word limit> | <measure> |
| <reference cap, ordering, citation style> | |
| <title rule> | |
| <abstract, key points, required statements> | |
| <audience, e.g. "most readers are not experts in your discipline"> | |
| <generality of evidence> | |

### 1.2 The sample

<!-- 10 to 15 recent articles from the venue, each confirmed as the published article (journal
     reference, DOI, or the arXiv comment), preferably from the authors' HTML versions. Say how
     many were measured in full, and the sample's limitations (authors' versions are not the
     copy-edited text; article types may differ from yours). List them in Appendix A. -->

### 1.3 Measurements

Run [`tools/check_lengths.py`](../tools/check_lengths.py) over each article and over the draft.
Body text only.

| Measure | Sample: median (range) | Draft |
|---|---|---|
| Body words | | |
| Abstract words | | |
| Sentence length, median words | | |
| Sentences under 10 words | | |
| Sentences over 30 / over 40 words | | |
| Paragraph length, median words | | |
| Sentences per paragraph, median | | |
| Paragraphs of one or two sentences | | |
| Sentences that open with a connective | | |
| Contrast markers per 1,000 words | | |
| "we" per 1,000 words | | |
| Hedges per 1,000 words | | |
| Questions in the body | | |
| Citation instances per 1,000 words | | |
| Figures; tables | | |
| Distinct acronyms | | |
| Caption length, median words | | |

### 1.4 What the sampled articles do

<!-- Openings (story or field?), where the thesis appears (after how many words?), signposting,
     paragraph shape, sentence shape, how terms are introduced ("X is a Y that Z"), what is defined
     versus assumed, use of "we", key-points boxes, headings, figures, citations, hedging, numbers.
     Quote short examples. -->

### 1.5 What the measurements say about the current draft

<!-- The diagnosis. Typical finding for a model-rewritten draft: not wordy inside sentences; the
     spare words are whole announcing sentences and facts stated two to four times; too few
     connectives; paragraphs too short. List repeated facts in a table: fact, where it appears. -->

---

## 2. Rules

<!-- Copy the rules from rules/prose-rules.md that apply. For each, add a check and one or two
     before-and-after pairs quoted from the current draft. Set R13's targets from 1.3, a little
     tighter than the sample where the author prefers short sentences. Add the flagged-words table
     (R14) from the draft's own vague words, with counts. -->

---

## 3. The sharpening pass

See [rules/sharpening-pass.md](../rules/sharpening-pass.md). Note here any paper-specific
protected items (fixed wording, names the examples rule requires) and the section order.

---

## 4. The author's rules against the venue evidence

Where a standing rule and the sample pull apart, say which wins and how.

| Author's rule | What the sample shows | Resolution |
|---|---|---|
| One idea per sentence, even if short | Sample median sentence ~20 words | The rule stands; an idea is one claim with its own reason or condition. Never split a claim from its "because". |
| One point per paragraph | Sample paragraphs ~110 words | The rule stands, with its converse: one paragraph per point. |
| Plain words, against established terms | Articles define a technical term once and reuse it | Both hold: established term, one-clause gloss, one citation; then the term alone. |
| <rule> | <evidence> | <resolution> |

---

## 5. Checklist

**A. Whole paper**
- [ ] Every term in `terminology.md` is defined once, at first use.
- [ ] The searches return only allowed hits.
- [ ] The first sentences of all sections, read in order, give the argument.
- [ ] No fact in the repeated-facts table is stated twice in the body.
- [ ] The length script meets the targets for every body section, or the log explains each miss.

**B. Each section**
- [ ] The first sentence states what the section establishes.
- [ ] No signpost of the form "In this section we".
- [ ] No paragraph argues a point outside the one message.
- [ ] Parallel subsections share an order but no frame.

**C. Each paragraph**
- [ ] Its first sentence states its one point.
- [ ] Three to six sentences, or it is the section's one transition.
- [ ] Each sentence's relation to the one before is stated or is plain sequence.

**D. Each sentence**
- [ ] It holds a claim, condition, number, citation or step of reasoning.
- [ ] Its subject is what it is about; no "Nothing", "There are", "What is missing is" frame.
- [ ] Every pointer has a noun; every institution has a verb that names its act.
- [ ] Each number has a unit, a denominator and a scope; each claim has one qualifier.
- [ ] No flagged word outside its allowed sense.

**E. Front matter**
- [ ] Abstract within the word range, following the six moves; no definition sentence.
- [ ] Key points: each bullet one repeatable claim, standing alone.

**F. Tables, figures, headings**
- [ ] Each caption: one sentence on what is shown, then symbols and units; within limits.
- [ ] Column heads are terms.
- [ ] Headings: at most six words; no question; no colon.

---

## Appendix A. The sample

## Appendix B. Measurements by article

## Appendix C. Method and limitations

<!-- What was counted, how sentences and words were split, word lists for connectives, hedges and
     intensifiers (see tools/check_lengths.py), and the limitations of the method. -->

## Appendix D. Sources of the venue guidance

## Calibration example

<!-- The passage the author rewrote by hand to show what they mean, verbatim, with their remark.
     It is the benchmark for the sharpening pass. -->

## The author's cuts on the latest draft

<!-- Each cut the author made, generalised as a rule, with the matching tightenings entry. -->

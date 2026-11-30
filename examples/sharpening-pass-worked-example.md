# Worked example: one paragraph through the sharpening pass

From the vision paper on which the playbook was developed. The paragraph is about who is liable
when a language-model agent acts for a person. The paper had earlier noted that a language model is
not a legal person.

## Before (75 words)

> Two parties can answer. The user is the accountable legal entity. The user can pass liability by
> contract to the operator, the company that runs the agent. For example, where the operator takes
> on the implementation, the operator is accountable for problems with the implementation and the
> user is responsible for the decisions they made. At the other end, an open-source agent offered
> "use at your own risk" leaves the user liable in every situation.

## S0. The ledger

- C1: either the user or the operator is liable.
- C2: the user is the liable legal entity.
- C3: the user can pass liability to the operator. Q: by contract.
- C4: where the operator takes on the implementation (Q), the operator is liable for problems with
  it and the user for the user's own decisions.
- C5: an open-source agent offered "use at your own risk" (K) leaves the user liable. Q: in every
  situation.
- T: "operator", defined here.

Counts: 5 claims, 3 conditions, 1 definition, 1 quotation.

## The steps that fired

- **S2.** "Two parties can answer." holds nothing that C2 and C3 do not state: delete (test 3;
  tightenings C7).
- **S3.** The terminology file moves the definition of "operator" to its first use, earlier in the
  paper, so the appositive "the company that runs the agent" goes, and the move is logged.
  "Accountable", "responsible" and "liable" may be one concept or three, so the pass asks:
  `[AUTHOR: do "accountable" and "responsible" here mean "liable"?]`. The text below assumes yes.
- **S4.** "At the other end," becomes "By contrast," (tightenings B8). "Problems with the
  implementation", in a sentence that has just named the implementation, becomes "problems with
  it" (G9).
- **S6.** C2 and C3 are a claim and its condition: join them.
- **S7, first attempt.** The rebuilt ledger lacks "legal entity", which C2 states and which answers
  the earlier point that a language model is not a legal person. Restore it.

## After (59 words, 21% shorter; 5 claims, 3 conditions, 1 quotation; the definition moved)

> The user, as the legal entity, is liable unless a contract passes liability to the operator. For
> example, where the operator takes on the implementation, the operator is liable for problems with
> it and the user for the decisions they made. By contrast, an open-source agent offered "use at
> your own risk" leaves the user liable in every situation.

**Stop.** A further cut, such as dropping "in every situation", would change a quantifier.

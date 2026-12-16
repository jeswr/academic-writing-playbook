# Paragraph plan for "<working title>"

<date> · iteration <n> · master · <spelling: US or UK>

<!-- The paragraph-level plan the writer writes from. It sits under structure.md: the structure
     holds the claim, decisions and section outline; the skeleton turns each section into numbered
     paragraph units with their key points, goals, decisions, evidence and first-use terms.
     Iterate it against goals.md and the comment register before every regeneration. It holds no
     draft prose: key points are notes, not sentences to copy. -->

Read `goals.md` first. The writer gets this plan, the decision log, the comment register, the
terminology, the forbidden-wording checklist, the stable-text manifest and the evidence folder,
never an earlier draft. The reviewer gets the same plan and the word budgets.

**Claim** · <the one claim, as structure.md states it>

**Evidence key** · <short codes for evidence files, e.g. E1 = evidence/<file>.md>. A unit's claim
may use only the evidence it lists.

**Space** · <word budget per section, with a reserve; how appendix material is counted>. Budgets
are hard: set before any prose, checked with `tools/check_budget.py`, and never raised to fit a
draft. When the text was too long, start at about half its current length.

## <Section name> · <budget> · <goals served>

<One line: what this section establishes for the reader.>

**<ID, e.g. I1> · <the paragraph's job, as a verb phrase> · <words>**  
<goals> · <decision IDs>  
Terms first used here: <terms, with their terminology IDs>.

- <Key point> [<evidence or decision>]
- <Key point> [<...>]
- [Waiting for: <the exact result or check this point needs, and where it will come from>]

<!-- Repeat per paragraph. Displays (tables, figures, listings) get their own units with what they
     show and the evidence behind them. -->

## Coverage checks

- Every decision in structure.md has a home here, or is marked superseded or production-only.
- Every comment in the comment register marked "handled" names the unit that handles it.
- Every goal has at least one unit and its evidence.
- Every term is introduced in the unit that first uses it.
- The unit allocations in each section sum to at most the section's budget.

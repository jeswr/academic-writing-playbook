# Keeping the paper, specification, code and evidence in step

A systems paper describes things that keep changing while it is written: a specification, the
code that implements it, and the measurements of that code. A comment on the paper can change
what the specification should say; a code change can make a paper sentence or a measured number
false. This file describes how a project keeps them in step without anyone having to remember
every link. It applies when the paper has upstream artefacts; a paper with none can skip it.

## The dependency graph

Keep one machine-readable graph, in the paper's private folder, with a node for each artefact
that can change and an edge for each "rests on" relation:

| Node kind | Examples |
|---|---|
| Code | a module, a test file, a circuit, a command-line tool, each by path glob |
| Specification | a document and, inside it, a section or a requirement id |
| Paper | each skeleton unit, plus the masters (structure, glossary, evidence index) |
| Evidence | each measurement set, with the full commit it measured and its run id |
| Build | derived outputs: the exported paper, the anonymised mirror, a demo page |
| Registry | each method, format or suite the work defines, with its status (`missing-spec`, `specified`) |

Edges say why the link exists: `implements` (code to specification), `describes` (paper unit to
specification section), `measures` (evidence to code), `cites` (paper unit to evidence),
`builds` (build to source). Each node has an **owner**: the person or agent session that brings
it back in step.

Beside the graph keep a **ledger**: for each dependent, the commit of each upstream it was last
brought in step with. A small checker reads both. It needs five commands:

- `diff`: given a change (a commit range), list the dependents it reaches, grouped by owner;
- `comment`: given a paper unit and a comment, list what the unit rests on (upstream) and what
  rests on it (downstream);
- `drift`: list every dependent whose upstream has changed since its ledger entry, and every
  comparison it cannot make (a missing clone, an unpushed commit) as unknown, never as in step;
- `coverage`: list each registry entry with no specification, and identifiers in the code that
  the registry lacks;
- `validate`: fail on any path, requirement id, unit or evidence folder that no longer exists, so
  a rename breaks the graph loudly.

## The rule

A change is done when every dependent the checker names has been brought in step (and
acknowledged in the ledger) or handed to its owner as a queued item.

## Comments flow down, then back up

Every paper comment enters the comment register first, as in Stage 7. Then the orchestrator runs
`comment` on the unit and classifies the comment:

| Kind | What it touches | Flow |
|---|---|---|
| Prose | wording, order, emphasis; no fact changes | The paper's masters only, then the write, review, revise loop. |
| Claim | what a method or format does, a term, a guarantee | **Down**: to the specification's owner with the comment and the upstream list. The owner rules, records the ruling in the specification's own decision log, and changes the specification; if behaviour changes, the code's owner gets a task. **Up**: the specification change's `diff` routes back to the paper units, the paper's decision log records a decision citing the ruling, and the affected units are regenerated from the masters. |
| Evidence | a number, a measurement, a missing experiment | **Down**: to whoever measures (and to the code's owner first if the code must change). **Up**: a new evidence node with its commit and run id, its ledger entry, the paper's evidence index, then a writing pass. |

The paper never states a claim that the specification or the code has not caught up with.
Where a deadline forces it, the paper names the version it describes.

## The other events

- **A code change**: before opening a pull request, run `diff`. Fix your own dependents in the
  same change where you can (the code's documentation, the specification's implementation notes);
  send each other owner its block. In a public pull request, list only public items (the
  specification sections and requirement ids affected); nothing about the unpublished paper.
- **A specification change**: run `diff` on it. It routes conformance work to the code owners, the
  paper units that describe the changed section, the derived builds, and any formal model.
- **A new method or format**: add its registry node, with status `missing-spec`, in the change
  that first adds it. Write its specification once its owner calls the design stable.
- **New evidence**: add the node with its full commit and run id, a `measures` edge to the code,
  and `cites` edges from the units that use it. `drift` then flags any cited set whose code has
  since changed, and the paper's owner decides between measuring again and naming the measured
  commit.
- **A test that keeps its name but changes what it accepts** is a specification change: say so
  to the specification's owner, because a path-based check cannot see it.

## The sweep

At least daily while several people or sessions work in parallel, and after any burst of merges,
one owner runs `validate`, `drift` and `coverage`, compares the paper units with the last
snapshot, and sends each owner one grouped message. The sweep catches what the per-change moves
miss, because it compares each dependent with the commit it was last brought in step with rather
than relying on anyone having run `diff`.

## Freezes

Near a deadline, freeze an owner in the graph: items for it are queued and acted on only when a
change makes a stated claim or number false. Reports mark frozen owners.

## Review

Every change made because of this process, in code, specification, paper masters, evidence or
the graph itself, passes the **design model** before it lands (see the
[README's model roles](../README.md#model-roles)). Design questions a sync item raises (how to
resolve a claim comment, the shape of a missing specification, whether to measure again) go to
the design model for ideas before the owner decides, and the decision log records its view.

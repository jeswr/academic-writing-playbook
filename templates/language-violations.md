Last updated: <date, time, timezone>.

<!-- Template from the academic writing playbook. Replace the invented examples with real ones from your own drafts as you find them. -->

# Language violations: what goes wrong, how to spot it, how to fix it

A living record for "<working title>". Version <n>, <date>. It sits beside `terminology.md` (which words to use) and `tightenings.md` (which words to cut). This file covers a different problem: sentences that are wrong or confusing in English. Examples are broken grammar, missing words, connectives that do not fit the logic, and claims that the wording does not support.

The file records types of slip, and it is the checklist for a language review after every full rewrite. A paper copies this generic version into its own `style/language-violations.md`. Every example below is invented. As reviews of your drafts find real slips, replace each invented example with a real one and add new types.

## How to use it

1. **Language pass (the orchestrator), after every rewrite and before publishing.** Work through the families in order: G grammar, M meaning and logic, T terms and words, S sentence shape, then P paragraphs. Read sentence by sentence for G to S, and paragraph by paragraph for P. Run each entry's Spot test. Fix each hit, or record why it stays.
2. **Language review (a model from a different vendor than the writer).** Run the review in a fresh context. Prefer a bare API call, with no coding tool or harness around the model. Send the prompt in the playbook's `prompts/language-review.md` and attach this file as the checklist. Triage the findings as for any other critique.
3. **One rewrite per sentence.** When several entries hit the same sentence, write one agreed rewrite and cite it from each entry. Partial fixes applied one by one do not compose.
4. **A fix must not change a claim.** A fix keeps every claim, number, citation, defined term and status. If the only good fix changes a claim, mark the sentence `[check]` and take it to the structure. Where the author has decided the wording, the author's wording wins. Check that the fix does not itself commit a listed violation. When rules pull apart, keep the meaning first, send any change of substance to the author, and among fixes that do both, take the shortest. A fix may run longer than the original when it must add a missing word, actor or definition.
5. **Error or clarity.** Class each hit as an *error* or a *clarity point*. An error is ungrammatical, or says something false or unintended: always fix it. A clarity point is correct English that a reader may stumble on: fix it when the fix is cheap and changes no claim.
6. **Grow it.** When a slip fits no entry, add a new entry. When a slip fits an entry, add it to that draft's review list, and to this file only if it is a clearer example than the one already here. Never renumber. Retire an entry by marking it "retired" with a reason.

Keep each draft's full list of slips in `style/language-reviews/<draft date>/`. Keep this file to types, with one to three examples each, so that it stays usable as a checklist.

Each entry gives **What** (the violation), **Spot** (a test or a search), **Example** (a "Before" sentence, then a "Fix"), and **From** (the writing framework, where the entry comes from one).

---

## G. Grammar

### G1. Verb stranded after a nested clause
**What.** A relative clause holds a second relative clause. The first clause's object (often "which") comes first and its verb comes last, after the second clause, so the reader loses who does what. A verb that cannot take the object it ends up with makes the sentence worse.
**Spot.** Find "which" or "that" clauses that contain another "that" or "which". Read the outer clause aloud as a sentence of its own. If it sounds wrong, split the sentence.
**Example.**
- Before: "The client sends a lease request, which a replica that the coordinator elected grants." Fix: "The client sends a lease request. A replica that the coordinator elected grants the request."

### G2. Verb with the wrong pattern after it
**What.** A verb is used with a preposition or an object that it does not take in standard English.
**Spot.** For each less common verb, check that the sentence uses it the way a dictionary example does. Watch especially: attest (to X, or that ...), authenticate (to), consist (of), comprise (no "of"), incur (a cost or a delay).
**Example.**
- Before: "The suite comprises of 40 programs." Fix: "The suite comprises 40 programs."
- Before: "Each client authenticates into the cluster once per session." Fix: "Each client authenticates to the cluster once per session."

### G3. Agreement with a compound subject
**What.** Two nouns joined by "and" take a plural verb.
**Spot.** Find "X and Y is" and "X and Y has". Test what the subject names: two nouns that name one unit ("research and development") can take a singular verb.
**Example.**
- Before: "The parser and the type checker shares one symbol table." Fix: "The parser and the type checker share one symbol table."

### G4. Pronoun with a wrong or unclear antecedent
**What.** "It", "they", "its" or "which" could point to two nouns, or points to a noun of the wrong number.
**Spot.** For every pronoun, name its noun. Nearness is a test, not a rule. If a nearer earlier noun of the same number exists, read the pronoun as that noun. If the meaning changes and the second reading is plausible, repeat the intended noun. See R15.
**Example.**
- Before: "When the cache forwards a request to the origin server, it records the time." "It" could be the cache or the origin server. Fix: "When the cache forwards a request to the origin server, the cache records the time."

### G5. Misplaced modifier or garden path
**What.** A phrase sits next to the wrong noun, or a participle first reads as the main verb, so the reader must parse the sentence again.
**Spot.** For each participle ("described", "offered", "bound") and each "such as" or "that" phrase, check which noun it sits beside. That noun should be the one it describes.
**Example.**
- Before: "We store results for queries in the cache that took longer than one second." The queries took longer, not the cache. Fix: "In the cache, we store results for queries that took longer than one second."
- Before: "A replica offered a stale lease rejects it." The sentence first reads as "a replica offered a lease". Fix: "A replica that is offered a stale lease rejects the lease."

### G6. An interruption between a noun and its clause
**What.** An aside sits between a noun and the clause that defines it, or between a subject and its verb. The reader must hold the noun across the aside.
**Spot.** In each definition, check that "X is a Y that ..." keeps "Y" and "that" together. Move asides (citations, "in the sense of", "which ...") into a sentence of their own. Do not move a "which" clause to the end of the sentence, where it attaches to the wrong noun.
**From.** Gopen and Swan (keep the subject close to its verb).
**Example.**
- Before: "A *snapshot* is a copy of the database, in the sense of multiversion concurrency control [4], that reflects every transaction committed before a chosen time." Fix: "A *snapshot* is a copy of the database that reflects every transaction committed before a chosen time. We use the term in the sense of multiversion concurrency control [4]."

### G7. A list whose items are different kinds of words
**What.** A list mixes verbs, nouns and adjectives, or quoted labels with unquoted ones, so it does not read as a list.
**Spot.** Read each list item in the place of the first one. Each must fit the same slot.
**Example.**
- Before: "The linter reports unused variables, missing imports and when a function shadows another." Fix: "The linter reports unused variables, missing imports and functions that shadow other functions."

### G8. A phrase used as a noun without marking it
**What.** A heading or label (often a verb phrase) is dropped into a sentence as if it were a noun.
**Spot.** Search for italicised or capitalised labels inside running text. Read each one in its sentence without the italics.
**Example.**
- Before (a paragraph headed "Retry on timeout" came earlier): "Batching also reduces *retry on timeout*." Fix: "Batching also reduces the number of retries after a timeout."

### G9. "Each" with a range that belongs to the whole set
**What.** "Each" makes a claim about every member, but the numbers given describe only the first and last members.
**Spot.** Find "each" followed by "from X to Y". Check the claim against the table row by row. If every member did change in the stated direction, the sentence is true and the hit is a clarity point, not an error.
**Example.**
- Before: "Each successive optimisation level reduced binary size, from 4.1 MB to 2.3 MB." The table shows that one level made the binary larger. Fix: "Across the optimisation levels, binary size fell overall, from 4.1 MB to 2.3 MB."

### G10. Tense that drifts within one account
**What.** One study or one scenario is told in two tenses with no reason: results in the past and then in the present, or a walkthrough in the present that ends in the past. The slip is an unmarked change of time within one event. A past result followed by a present inference ("We observed X. The observation limits Y.") is not a slip.
**Spot.** In each paragraph that reports one study or tells one scenario, list the tense of each main verb. More than one tense needs a reason.
**Example.**
- Before: "We ran the benchmark on 12 machines. With the cache disabled, 310 requests time out; with the cache enabled, 14 timed out." Fix: "We ran the benchmark on 12 machines. With the cache disabled, 310 requests timed out; with the cache enabled, 14 timed out."

### G11. "Nor" after an affirmative sentence
**What.** "Nor" continues a negation, so it needs a negative clause just before it. After an affirmative sentence the reader looks for a negation that is not there.
**Spot.** Search for "Nor" at the start of a sentence. Check the sentence before it for "not", "no", "never" or "neither". If it has none, write "No ..." or "... does not ...".
**From.** Chicago Manual of Style ("nor" continues a preceding negative).
**Example.**
- Before: "The protocol encrypts every message in transit. Nor does it authenticate the sender." Fix: "The protocol encrypts every message in transit. However, it does not authenticate the sender."

### G12. A qualifier whose reach over a list is unclear
**What.** A negation, an exception or a closing qualifier can apply to one item of a list or to all of them. Both readings are grammatical, so no misplaced phrase gives the slip away (compare G5).
**Spot.** Bracket the items of the list. Read the qualifier once with the nearest item and once with every item. If the truth changes, move the qualifier next to its item or state its reach.
**From.** Chicago Manual of Style (placement of modifiers; parallel construction).
**Example.**
- Before: "The library supports reads, writes and transactions on a single shard." The limit can apply to transactions or to all three operations. Fix, if it applies to transactions alone: "The library supports reads, writes and single-shard transactions."

---

## M. Meaning and logic

### M1. A dropped part of a promised list
**What.** One clause sets up several things (who acts, when, under what authority), and the next clause delivers only some of them.
**Spot.** When a sentence says what someone "learns", "checks" or "needs", compare it with the clause before. Every item set up there should appear, or the omission should be deliberate.
**Example.**
- Before: "Each log entry records which node wrote a value, at what time and under which lease, so a reader learns the writer and the time." Fix: "Each log entry records which node wrote a value, at what time and under which lease, so a reader can check all three."

### M2. A circular or self-referring definition
**What.** A term is explained using itself, or only by naming the thing that owns it, so the reader learns nothing new.
**Spot.** In each definition, cover the term and read the explanation. If the explanation still needs the term, rewrite it in plain words.
**Example.**
- Before: "A *consistent snapshot* is a snapshot whose contents are consistent." Fix: "A *consistent snapshot* is a copy of the database that reflects every transaction committed before one chosen time and no later transaction." [check: the definition the authors intend]

### M3. A category error: the wrong kind of thing
**What.** The sentence gives a thing a property that belongs to a different kind of thing: a plan measured in percent, a vocabulary described as an interface, a data format listed among the parties.
**Spot.** For each subject and its predicate, ask whether a thing of that kind can have that property. Check units especially.
**Example.**
- Before: "Adding the index changed the query plan by 40%." A plan has no percentage. Fix: "Adding the index reduced the plan's estimated cost by 40%." [check: match the measurement]

### M4. The wrong doer for the verb
**What.** An abstract thing (a specification, a policy, a property) is made to do something that only a person, an organisation or a program can do: notify, catch, deter.
**Spot.** For each verb, ask who or what does the action. If the subject cannot, name the real doer or change the verb. A verb with an ordinary non-personal sense ("the results suggest") is not a violation. See R16.
**Example.**
- Before: "The specification notifies clients when a certificate is revoked." Fix: "The specification defines how a server notifies clients when a certificate is revoked." [check: which party notifies]

### M5. A connective that does not fit the logic
**What.** "Instead", "so", "hence", "therefore", "however" or "because" claims a relation between sentences that does not exist.
**Spot.** For each connective, state the relation it claims ("instead of what?", "therefore, because of what?"). If you cannot, change or delete the connective. If the relation is right but a step is missing, see M11. See R20.
**Example.**
- Before: "The test set contains 2,000 images. Therefore, we trained the classifier for 30 epochs." Fix: "The test set contains 2,000 images. We trained the classifier for 30 epochs."

### M6. A claim stronger than the evidence
**What.** A verb or a scope says more than the paper shows: "eliminates" where the test found none, "every" where a sample was checked.
**Spot.** Check each strong verb (resolve, eliminate, guarantee, prevent, prove) and each "only", "no", "every" and "most" against its evidence. Check that a sentence and its table or caption use the same verb. See R17.
**Example.**
- Before: "The patch eliminates data races in the scheduler." The evidence is 500 test runs in which the race detector reported none. Fix: "With the patch, the race detector reported no data races in the scheduler in 500 test runs." The claim is now narrower, so the author confirms it [check].

### M7. A comparison with nothing to compare to
**What.** "Stronger", "better" or "more efficient" appears with no "than".
**Spot.** Search for comparatives ("-er", "more", "less") and check that each has its baseline in the same sentence or the one before. Do not add a baseline that the paper does not support.
**Example.**
- Before: "The new allocator is faster on small objects." The previous paragraph benchmarks it against the default allocator. Fix: "The new allocator is faster on small objects than the default allocator."

### M8. A sentence that adds nothing
**What.** A sentence, often a denial ("X is not Y"), that the reader did not need, or whose claim is made elsewhere, and that raises a question it does not answer.
**Spot.** Delete the sentence. If no claim, number or definition is lost, or the claim is made clearly elsewhere, leave it deleted. See R7 and R9.
**Example.**
- Before: "We store each key with a version number. The version number is not a timestamp. A reader compares version numbers to find the newest value." Fix: delete the second sentence if nothing later depends on the distinction; keep it if readers are likely to take the version number for a timestamp.

### M9. A sentence not connected to its neighbours
**What.** A true sentence is dropped between others with no link, so the reader cannot tell why it is there.
**Spot.** For each short sentence, ask how it relates to the sentence before. If no connective or shared noun answers the question, add the link or move the sentence. The link word alone often repairs the slip; do not add a claim to make the connection.
**Example.**
- Before: "A type checker rejects programs that misuse a value. Tests run the program on chosen inputs." Fix: "A type checker rejects programs that misuse a value. Tests, by contrast, run the program on chosen inputs."

### M10. A pointer where the point should be
**What.** The sentence tells the reader where the content is ("the second route of Section N", "the safeguards described above") and does not say it. In the worst case a whole item is a pointer and never states its point.
**Spot.** For each "of Section N", "above", "below" and "(Section N)", cover the reference and read the sentence. If it no longer says what happens or why it matters, put the content in. Keep the reference in parentheses, if at all.
**From.** Pinker (the curse of knowledge); US Federal Plain Language Guidelines (answer the reader's question where it arises).
**Example.**
- Before: "The baseline lacks the safeguards of the previous section." The previous section names two: checksums and write-ahead logging. Fix: "The baseline lacks checksums and write-ahead logging."

### M11. A "so" that skips a step
**What.** The relation is right, but a premise is missing: the step from reason to conclusion is in the writer's head.
**Spot.** For each "so", "hence", "therefore" and "because", write the missing "because ..." in the margin in one line. If the line contains a fact that is not in the paragraph, add the fact.
**From.** Pinker (skipped steps and unstated assumptions).
**Example.**
- Before: "The index fits in memory, so queries return in under a millisecond." The design section says the index is loaded into memory at start-up and that a disk read is the dominant cost. Fix: "The index is held in memory, so a query needs no disk read and returns in under a millisecond."

### M12. A change of setting the reader is not told about
**What.** A sentence moves between the concept in general, the paper's design and the paper's tests without saying so. Each clause can be true in its own setting.
**Spot.** Add "in general", "in our design" or "in our tests" before the claim. If the choice changes whether the claim is true, say which setting is meant.
**From.** Pinker (the writer knows which setting is meant; the reader needs a cue).
**Example.**
- Before: "No leader failed during the trial, so leader election does not affect availability." The sentence starts in the trial and ends in a general claim. Fix: "No leader failed during the trial, so the trial does not show how leader election affects availability."

### M13. A missing event between steps
**What.** A sentence presupposes an action, a decision or a document that the narrative has not introduced. Unlike M1, nothing was promised; the reader meets the result of a step that the text never showed.
**Spot.** At every "then", every definite article and every change of state, ask when the thing first existed and who brought it about.
**From.** Gopen and Swan (give the context before the new information).
**Example.**
- Before: "The client opens a connection and sends a query. The server then validates the token and returns the rows." No token has appeared. Fix: "The client opens a connection, obtains a token from the login service and sends the token with a query. The server then validates the token and returns the rows." [check: where the token comes from]

### M14. A change of counting unit or population
**What.** Adjacent results count different things (queries, runs, requests) or come from different samples, and the change is not marked. Correct numbers then invite a false comparison.
**Spot.** Underline the noun after every count, and the population the count comes from. Check that the reader can tell what each number counts and how it relates to the number before. See R17.
**From.** Gopen and Swan (context before new results).
**Example.**
- Before: "The optimiser sped up 31 of the 40 queries. With a cold cache, 55 ran slower." The method section says each query also ran 5 times with a cold cache, 200 runs in all. The first count is of queries and the second is of runs. Fix: "The optimiser sped up 31 of the 40 queries. In the 200 cold-cache runs, 55 were slower with the optimiser than without it."

### M15. Evidence stated as the conclusion
**What.** The sentence states what someone may conclude as if the evidence itself established it: a signature as proof of safety, a correlation as proof of cause, a log as proof of fault.
**Spot.** For each claim about what a signature, a log, a mapping or a test "shows", "proves" or "gives", ask what the evidence establishes and who draws the further conclusion.
**Example.**
- Before: "The signature proves that the package is safe to install." Fix: "The signature shows that the signing key's holder signed the package and that it has not changed since." Whether the package is safe is a further judgement about that holder [check: the author's claim].

### M16. A category whose edges overlap another
**What.** A defined term is stated so broadly that it swallows a neighbouring category that the text keeps separate.
**Spot.** For each pair of terms defined close together, ask whether anything falls under both. Overlap is a slip only where the argument needs the two kept apart. Where it does, narrow one definition.
**Example.**
- Before: "A *cache miss* is any request that the cache does not answer." The paper counts malformed requests, which the cache rejects, as a separate category. Fix: "A *cache miss* is a valid request for which the cache holds no entry."

### M17. A conclusion stated before its evidence
**What.** A results section or paragraph opens with the conclusion that its results are meant to support, at full strength. The reader meets a claim before any evidence, and the results read as decoration.
**Spot.** In each results section or paragraph, find the first sentence that states a finding. If it states the finding more strongly than the results that follow support, or before the reader knows what was measured, move it after the method and the numbers and phrase it as a summary. The opening sentence can still say what the section tests (R18).
**Example.**
- Before (first sentence of an evaluation): "Incremental compilation makes builds faster for projects of every size." The study measured 12 projects. Fix: open with what was built and how it was measured, give the results, then summarise them: "Across the 12 projects, incremental compilation shortened the median build time."

### M18. A running example that contradicts itself
**What.** The running example says one thing in one place and something that cannot also be true in another: how many of a thing exist, who decided what, in what order events happened. Each passage reads well alone.
**Spot.** Write a fact sheet for the example: the people and components, how many of each, who decides what, and the order of events. Check every later mention against the sheet.
**From.** Chicago Manual of Style (editing for internal consistency).
**Example.**
- Before (introduction): "The service runs on three replicas." Before (walkthrough, later): "The fifth replica rejects the write." Fix: make the two passages agree. [check: which count is right]

### M19. Events told out of the order in which they happen
**What.** A story or a procedure reports an effect before the decision or step that allows it, with no marker such as "first" or "before that". All the events are present (compare M13), but the reader builds the wrong sequence.
**Spot.** In every walkthrough and story, label each verb with its stage (proposed, checked, approved, sent, received) and read the labels in order. A later stage should not come first.
**From.** US Federal Plain Language Guidelines (steps in the order the reader meets them); Gopen and Swan (context before what depends on it).
**Example.**
- Before: "The coordinator commits the transaction, and each participant votes on whether it can commit." Fix: "Each participant votes on whether it can commit, and the coordinator then commits the transaction."

### M20. A purpose or heading that assumes the finding
**What.** A purpose clause ("To measure how much X improves Y"), a question or a heading takes for granted the result that the study or section is meant to show.
**Spot.** For each "to test how", "to show how" and each heading that judges, ask whether a null result could be reported under it. If not, make the wording neutral ("whether").
**From.** Hyland (hedges and boosters in academic writing).
**Example.**
- Before: "To measure how much prefetching improves load time, we loaded 50 pages with and without it." Fix: "To measure how prefetching changes load time, we loaded 50 pages with and without it."

### M21. An example that does not show its claim
**What.** A claim is illustrated with evidence about something nearby, and the step that links the two is left to the reader.
**Spot.** For each example, write "The example shows X because ...". If the "because" needs a fact that the paragraph does not give, state the fact or choose another example. See R11.
**From.** Toulmin (claim, data and the warrant that links them).
**Example.**
- Before: "Developers ignore compiler warnings. For example, the median project in our sample has 140 open issues." Open issues are not warnings. Fix: replace the example with evidence about warnings, or state the link between open issues and warnings. [check: what the data supports]

### M22. An effect credited to one part of a bundled comparison
**What.** The subject of "cut", "improved" or "stopped" names only one of several things that differ between the compared setups. The numbers can be right and the sentence still wrong.
**Spot.** Write the two setups side by side and cross out what is the same. Check that the sentence names everything that is left. If it does not, name every difference, or report the contrast without a cause.
**From.** Gopen and Swan (the context a reader needs for a result); Williams (the subject is the real doer).
**Example.**
- Before: "The new index cut median query time from 90 ms to 12 ms." The second setup also moved the data to solid-state disks. Fix: "With the new index on solid-state disks, median query time was 12 ms, against 90 ms for the old setup." The sentence no longer credits either change alone.

### M23. One modal for what is possible, what is allowed and what is required
**What.** "Can", "may", "must" or "only" leaves open whether a thing is technically possible, permitted by a rule, required by the design or binding in law. In security prose a forbidden act often stays possible.
**Spot.** Put "is able to", "is allowed to", "our design requires" and "the law requires" in place of the modal. If more than one fits and the difference matters, name where the constraint comes from.
**From.** US Federal Plain Language Guidelines (requirements, recommendations and permissions).
**Example.**
- Before: "A follower cannot accept writes." The sentence does not say whether a follower is unable to or is forbidden to. Fix, if the protocol sets the rule: "The protocol forbids a follower to accept writes."

### M24. Two sentences placed as if one supports the other
**What.** Two adjacent sentences sit as cause and effect, claim and evidence, or claim and limit, with no connective, and the evidence does not support the relation a reader infers.
**Spot.** Between each pair of adjacent sentences, try the connective the order implies: "because", "so", "although", "therefore". If it is true, leave the pair or add it. If it is false, separate the sentences or state the relation the evidence does support.
**From.** Gopen and Swan (the reader infers the link from position); academic-research-skills writing quality check.
**Example.**
- Before: "The cache holds the last 1,000 results. Query latency fell by half." The order implies that the cache caused the fall. Fix, if only the cache changed: "After the cache was added, query latency fell by half." [check: what else changed]

---

## T. Terms and words

### T1. An acronym or code the reader has not been given
**What.** An acronym is used without its expansion at first use, or a code (an identifier from a catalogue or a standard) is used where the reader needs the name.
**Spot.** List every all-capitals token and check its first use in the body. In prose, give a catalogue code together with its name; tables may keep bare codes. A short description of what an obscure standard does often helps more than its expansion. See R6.
**Example.**
- Before: "The store uses MVCC to serve reads." Fix: "The store uses multiversion concurrency control (MVCC) to serve reads."

### T2. A term that appears once and is never explained
**What.** A noun phrase sounds technical but is defined nowhere, and is often used once.
**Spot.** For each technical-sounding noun phrase, search the draft for it. If it appears once and is not defined, define it, replace it with plain words, or cut it. Keep paired terms paired.
**Example.**
- Before: "The planner consults the affinity ledger before it places a job." Fix: "Before it places a job, the planner consults its record of which machine last ran that job." [check: what the record holds]

### T3. A vague verb that hides several actions
**What.** "Finds", "handles", "processes" or "applies" stands in for steps that the reader needs to see.
**Spot.** For each such verb, ask "how?". If the answer is two or more steps that matter to the argument, name them. See R14.
**Example.**
- Before: "The pipeline processes each log file." The design section lists three steps. Fix: "The pipeline parses each log file, drops duplicate entries and writes the remaining entries to the index."

### T4. "This", "these" or "those" with no clear noun
**What.** A bare demonstrative points back to a whole sentence or paragraph.
**Spot.** Search for "this", "these" and "those" not followed by a noun, and for "That" at the start of a sentence. A search for every "that" returns mostly relative clauses. See R15.
**Example.**
- Before: "A worker can crash between the two writes. We add a write-ahead log to handle this." Fix: "A worker can crash between the two writes. We add a write-ahead log to recover from such crashes."

### T5. A phrase native speakers would not use
**What.** Each word is correct, but the combination is not idiomatic.
**Spot.** Read the phrase aloud. If you would not say it, find the usual phrase. Check every fix the same way. A fix that swaps one phrase for another must keep the claim (rule 4 of "How to use it").
**Example.**
- Before: "We made an experiment with 24 participants." Fix: "We ran an experiment with 24 participants."

### T6. Register: slang and images that mislead
**What.** Colloquial words or images appear in a research article, especially ones that say something the paper does not mean.
**Spot.** Check every heading and every verb that carries an image ("chokes", "kills", "rescues"). Ask whether the image is accurate.
**Example.**
- Before: "Garbage collection kills throughput." "Kills" suggests that throughput falls to zero. Fix: "Garbage collection reduces throughput." [check: give the measured reduction]

### T7. Two near-synonyms where one will do
**What.** An "X and Y" or "X or Y" pair whose two words mean almost the same thing.
**Spot.** For each pair of verbs or adjectives joined by "and" or "or", ask whether the paper uses the difference. If not, keep one. A pair that the author chose deliberately stays.
**Example.**
- Before: "The design is robust and resilient to node failures." Fix: "The design is resilient to node failures."

### T8. A term that does not match the work it cites
**What.** The paper names a concept differently from the source cited for it. A mismatch is a prompt to check the source, not always an error. See R2.
**Spot.** For each named concept with a citation, compare the name with the cited title and abstract.
**Example.**
- Before: "as in optimistic locking [7]", where the title of reference [7] calls the technique "optimistic concurrency control". Fix: "as in optimistic concurrency control [7]".

### T9. A technical term spelled the wrong way
**What.** An established technical compound is written in a non-standard form.
**Spot.** Check established compounds ("read-only", "machine-readable", "lock-free", "write-ahead") against their usual spelling. Not every compound needs a hyphen after its noun.
**Example.**
- Before: "The replica is read only during recovery." The sentence can mean that nothing reads the replica at other times. Fix: "The replica is read-only during recovery."

### T10. "The" or "our" for something the reader has not met
**What.** A definite article or a possessive presents a thing as known at its first appearance: a simulated workload, a set of recorded runs, a named piece of software, a figure that comes later.
**Spot.** For each "the + noun", "our + noun" and proper name, search back for its first mention. If the current use is the first and the reader cannot tell which thing is meant, introduce it.
**From.** Pinker (the curse of knowledge); Gopen and Swan (context before new material).
**Example.**
- Before (nothing earlier says that the workload is simulated): "The simulated workload issues 500 requests per second." Fix: "We drive the system with a simulated workload that issues 500 requests per second."

### T11. A role that changes name or owner
**What.** Nearby passages give the same component different names, or give one action to different components, so the reader cannot tell whether they are the same. See R1.
**Spot.** For each component in the definition, the figure and the walkthrough, underline its name and its verbs. Check that the same component keeps the same name and does the same things.
**From.** US Federal Plain Language Guidelines (use the same term for the same thing).
**Example.**
- Before: "The coordinator assigns each task to a worker. The master then records the assignment." Fix, if one component does both: "The coordinator assigns each task to a worker and records the assignment." [check]

### T12. A defined term used in a sense its definition excludes
**What.** A term with a careful definition comes back in a looser sense. T11 is a thing that changes its name; T12 is a name that changes its meaning. See R4.
**Spot.** For each defined term, search every use and put the definition in its place. If the sentence becomes false or odd, use another word.
**From.** US Federal Plain Language Guidelines (define a term once and use it only in that sense).
**Example.**
- Before (the paper defines a *transaction* as a group of operations that commit or abort together): "Each transaction between the browser and the server takes 40 ms." Fix: "Each exchange between the browser and the server takes 40 ms."

### T13. A term used before it is defined
**What.** A defined term, or a technical verb, appears a sentence or more before its definition. T10 is "the" for a new thing; here the word itself is new. See R6.
**Spot.** For each definition in italics, search backward for the term. If it appears earlier, move the definition up or use plain words in the early place.
**From.** Pinker (the curse of knowledge); Gopen and Swan (context before new material).
**Example.**
- Before: "The planner skips every partition that the predicate excludes. A *partition* is a contiguous range of keys stored on one node." Fix: give the two sentences in the other order.

### T14. Number style that changes within a passage
**What.** Numerals and words are mixed for counts of one kind in one sentence, so the reader wonders whether the change means something.
**Spot.** List the counts in each sentence. Counts of the same kind take the same form. The venue's house style comes first; where it is silent, use numerals for measured results.
**From.** Chicago Manual of Style (numbers).
**Example.**
- Before: "Of the 12 participants, nine finished all 3 tasks and three finished two." Fix: "Of the 12 participants, 9 finished all 3 tasks and 3 finished 2."

---

## S. Sentence shape

### S1. Stacked asides
**What.** Several appositives or parentheticals sit in one sentence (each tool or standard followed by what it is and its status), so the main clause is hard to find.
**Spot.** Count the asides set off by commas or parentheses. With more than one in a sentence, move the status into a short sentence of its own or into a table. Keep the exact status ("draft", "beta", "proposed standard"), never a stronger one.
**Example.**
- Before: "The service uses Quill, a consensus library, to order writes, and Tern, an embedded key-value store, still in beta, to persist them." Fix: "The service orders writes with the Quill consensus library and persists them in Tern, an embedded key-value store. Tern is still in beta."

### S2. A bare number in parentheses
**What.** A number in parentheses whose meaning the reader must guess.
**Spot.** For each number in parentheses, check that the text says what it counts. See R17.
**Example.**
- Before: "The detector flagged the faulty builds (17 of 20)." The reader cannot tell whether 20 builds were faulty or 20 were tested; the method section says 20 were faulty. Fix: "The detector flagged 17 of the 20 faulty builds."

### S3. Old and new in the wrong order
**What.** Readers expect a sentence to open with what they already know and to end on the new point. The slip is a sentence that opens with unfamiliar names and ends on an old or generic phrase ("such records", "two widely used structures"), so the emphasis falls on what the reader knew.
**Spot.** Look at the last five words before the full stop and ask whether they are what the sentence is for. Look at the first five and ask whether the reader has met them. If the end is old and the start is new, swap them.
**From.** Gopen and Swan (topic and stress positions); Williams (old before new).
**Example.**
- Before: "Bloom filters [3] and cuckoo filters [8] are two widely used structures of this kind." Fix: "Two widely used structures of this kind are Bloom filters [3] and cuckoo filters [8]."

### S4. A colon in place of a connective
**What.** A colon joins two statements and leaves the reader to work out the relation: because, so, for example, instead. The worst cases join a fact to a recommendation, so one sentence does two jobs.
**Spot.** Replace each colon that is not followed by a list or a definition with the word it stands for. If no single word fits, split the sentence and write the connective. Flag any paragraph with three or more such colons.
**From.** Gopen and Swan (one function per unit; do not make the reader infer the link).
**Example.**
- Before: "The cache was cold: the first run took 4 s." Fix: "Because the cache was cold, the first run took 4 s."

### S5. An action buried in a noun
**What.** The action of the sentence sits in an abstract noun ("analysis", "identification", "comparison"), and the real actor (we, the tool, the participants) is missing. The type includes "There are ..." openings, which spend the subject and verb on nothing.
**Spot.** Circle the subject and the main verb. If the subject is an "-ion", "-ment", "-ity" or "-ing" noun, or the verb is "is", "has" or "there are", ask "who does what?" and make the answer the subject and verb. See tightenings groups D and F.
**From.** Williams (characters as subjects, actions as verbs); Pinker (zombie nouns); US Federal Plain Language Guidelines (hidden verbs).
**Example.**
- Before: "Analysis of the traces by the profiler leads to the identification of hot loops." Fix: "The profiler analyses the traces and identifies hot loops."
- Before: "There are three techniques for the reduction of lock contention." Fix: "Three techniques aim to reduce lock contention."

### S6. Too many claims in one sentence
**What.** A sentence chains three or more separate claims, each with its own citation, so no claim gets the emphasis and the reader cannot tell which citation supports which. S1 is about asides around one claim; S6 is about several full claims.
**Spot.** Write down what the reader should remember from the sentence. Give each claim its own sentence if the answer holds two findings and an inference, if the sentence has three claim-carrying verbs, or if it runs past about 35 words with a semicolon.
**From.** Williams (the shape of long sentences); Gopen and Swan (one stress position per sentence); US Federal Plain Language Guidelines (one idea per sentence).
**Example.**
- Before: "Write-ahead logging adds one disk write per transaction [2], group commit shares that write among several transactions [5], and battery-backed memory removes it [9], so durable commits need not limit throughput." Fix: "Write-ahead logging adds one disk write per transaction [2]. Group commit shares that write among several transactions [5]. Battery-backed memory removes the write [9]. Durable commits therefore need not limit throughput."

### S7. A passive that hides the doer the reader needs
**What.** A passive with no "by" phrase, in a sentence whose point is who does or guarantees something. A passive whose doer is obvious or does not matter is fine.
**Spot.** For each passive ("is", "are", "was" or "been" with a past participle) that has no "by", ask "by whom?". Make the doer the subject if the answer is a component, a party or the authors, and the sentence is about responsibility, enforcement or what was tested. See R16.
**From.** US Federal Plain Language Guidelines (active voice; say who is responsible); Williams.
**Example.**
- Before: "Requests without a valid token are rejected." The reader cannot tell whether the proxy or the service rejects them. Fix: "The proxy rejects requests without a valid token." [check: which component]

### S8. One verb stretched across unlike objects
**What.** A list is grammatically parallel, but its one verb fits only some of the objects.
**Spot.** Read the verb with each object on its own. Ask of each pair whether you would write it.
**From.** US Federal Plain Language Guidelines (direct verbs).
**Example.**
- Before: "The build took 14 minutes, 6 GB of memory and 32 cores." Fix: "The build took 14 minutes and used 6 GB of memory and 32 cores."

### S9. A long subject that delays the verb
**What.** The subject is a long phrase, often an "-ing" phrase with clauses of its own, so the verb arrives 15 or more words in. G6 is an aside that interrupts a short subject; here the subject itself is long.
**Spot.** Count the words before the main verb. Past about 12, make the doer the subject or split the sentence.
**From.** Williams (short, concrete subjects); Gopen and Swan (keep subject and verb together).
**Example.**
- Before: "Replacing the lock that every thread acquires before it reads the shared table, which the profiler showed to be the main point of contention, with a lock-free queue doubled throughput." The verb comes after 28 words. Fix: "The profiler showed that the main point of contention was the lock that every thread acquires before it reads the shared table. Replacing that lock with a lock-free queue doubled throughput."

### S10. Two ideas joined by "and"
**What.** Two separate claims, often a fact and a proposal, are joined with ", and". The "and" hides the real link (because, but, so), or no link exists. S6 covers three or more claims.
**Spot.** For each ", and" between two full clauses, ask whether the second clause could stand under another heading, or whether the true link is "because", "but" or "so". If either holds, split the sentence or write that word. A claim keeps its own reason or condition (R21).
**From.** US Federal Plain Language Guidelines (one idea per sentence); Williams.
**Example.**
- Before: "Most file systems cache metadata, and our tool must flush the cache before each run." The link is causal. Fix: "Because most file systems cache metadata, our tool must flush the cache before each run."
- Before: "The parser is written in Rust, and we plan a user study for next year." Fix: two sentences, each in the paragraph where it belongs.

---

## P. Paragraphs

Most entries in the other families test a sentence. The entries in this family test a paragraph or compare paragraphs.

### P1. A paragraph with two jobs, or with no stated point
**What.** A paragraph changes job partway with no break (a gap in earlier work, then the authors' proposal), or lists items of one kind without saying what kind.
**Spot.** Write a three-word label for the paragraph's job. If the label needs "and", consider a split where the job changes. A gap and the proposal that answers it may share a paragraph; split them when the proposal needs sentences of its own. If no sentence states the label, add a short point sentence at the start. See R19.
**From.** Gopen and Swan (one function per unit of discourse); Williams (each paragraph needs a point the reader can find).
**Example.**
- Before: a related-work paragraph describes four caching systems, and its last three sentences present the paper's own design. Fix: start a new paragraph at the first sentence about the paper's design.
- Before: a closing paragraph lists five limitations with five different subjects, and no sentence says that they are limitations. Fix: open the paragraph with a sentence that says what the items are.

### P2. A signpost that narrates instead of guiding
**What.** A sentence describes what the paper is doing ("We present ...", "The result is ...") without telling the reader anything about the subject or how to read what follows.
**Spot.** Find each sentence whose subject is "we", "this section", "the result" or "Table N" and whose verb is "present", "discuss", "describe" or "is". Ask whether it states a fact or gives the reader a usable map. If neither, cut it or replace it with a map. See R7 and tightenings group A.
**From.** Pinker (metadiscourse only where it saves the reader work).
**Example.**
- Before: "In this section we present our evaluation and discuss the results." Fix: delete it. If the section needs a map, give one that says something: "Each experiment varies one parameter." [check: the method]

### P3. A cluster of definitions
**What.** Three or more new terms are defined in sentences that follow one another, before the reader needs them, so the paragraph reads as a glossary and its point is lost.
**Spot.** Count the definitions in italics in each paragraph. With three or more, ask which terms the paragraph's own point needs, and define the others where they are first used.
**From.** Pinker (bring in a concept when the reader needs it); US Federal Plain Language Guidelines (few definitions, in context).
**Example.**
- Before: one paragraph defines *shard*, *replica*, *leader*, *lease* and *epoch* in five sentences, before the design uses any of them. Fix: define *shard* and *replica* in that paragraph, because its point needs them. Define each of the other three where the protocol first uses it.

### P4. The same connective in the same slot of every subsection
**What.** One connective opens the same move in every parallel subsection, whatever the logic. Where the paragraph before states nothing that the new paragraph contrasts with, the word signals a contrast that does not exist. See R12.
**Spot.** List the first word of each paragraph across the parallel subsections. Where one connective repeats, ask of each use "however, in contrast to what?". Keep the connective only where the answer is in the paragraph before.
**From.** Gopen and Swan (a connective states the relation the reader needs); Williams.
**Example.**
- Before: "However," opens the limitations paragraph in all six subsections of a survey. In one subsection the paragraph before reports no strength of the method: "However, the method needs labelled data." Fix: "The method needs labelled data."

### P5. A paragraph that could appear unchanged in another paper
**What.** A paragraph of general background, motivation or praise for the field says nothing that this paper's argument uses.
**Spot.** Ask whether the paragraph could be pasted unchanged into another paper on the same topic. If so, name what this paper needs from it: a definition, background the reader needs for a later section, a required statement, or a step in the argument. If nothing, cut it; if something, rewrite it around that need.
**From.** academic-research-skills writing quality check ("paragraph that does no work for this paper").
**Example.**
- Before: an introduction opens with "Data privacy has become increasingly important in recent years." Fix: open with the specific privacy problem the paper solves, for example what a verifier learns today when it checks a credential.

---

## Adding an entry

1. Give the entry the next free ID in its family (G, M, T, S or P). Open a new family only if none fits.
2. Write What, Spot and at least one real example, with its location in the draft and its fix.
3. Name the writing framework, if one applies.
4. Check the fix against the other entries.
5. Update the version line and the log.

## Log

| Version | Date | Change |
|---|---|---|
| 1.0 | <date> | Copied from the academic writing playbook (templates/language-violations.md, playbook version 1.2.0). |

---
name: mpa-agent-instructions
description: "Guidance for writing and trimming instructions that agents read and for evaluating prompt changes. Use when writing, editing, or auditing a system prompt, AGENTS.md, CLAUDE.md, GEMINI.md, a skill, a tool description, or a prompt or skill eval."
---

# Instructions for agents

Model-specific advice ages quickly; keep model names and provider parameters out of always-loaded files and check official docs when a decision turns on one.

## What to write

- Include the reason so the rule generalizes to unlisted cases. Scope absolutes ("do not X when Y"), keeping bare absolutes for true invariants. Use plain wording; capitals, threats, and urgency can make some models over-apply rules and stall routine work.
- State the goal, constraints, and what done means rather than scripting steps, unless side-effect order matters. Where effort is configurable, calibrate it instead of prompting thinking depth in prose ("think step-by-step", "answer directly") or asking for written-out reasoning in the reply, which some models decline.
- State scope latitude (task-only edits versus broader refactoring) and who owns the code, weighing cleanup against diff size and token cost; some models weigh ownership above a scope limit, so keep the two consistent.
- Where a technique has an established name (optimistic UI, linearizable read, coyote time), use the name and state beside it the requirement that matters here. A name the model knows is shorter than a paraphrase and often less ambiguous, but it does not say which of its failure cases the task must handle.
- A tool written for agents returns what the next step needs: readable names next to bare IDs, output bounded by pagination or truncation with a note that says so, and an error that says what to change. Measure a change to a tool description on held-out tasks, like a prompt change.

## What to leave out

- Measure what loads: the size of every always-loaded file and of each skill description. That text is paid for in every session, so it holds only what every task needs. What some tasks need goes into a file that loads on demand (progressive disclosure), under a name and description that say when to open it.
- For each sentence, ask what goes wrong without it. Delete a sentence that repeats what the code, the types, a configuration file, or a command's output already shows; it goes stale when they change.
- A rule that a formatter, linter, type check, test, hook, or permission rule can enforce belongs in that tool. Move it there, see the tool fail on a violation, and then delete the sentence; a check that cannot fail enforces nothing.
- Write what is left, the judgment that no tool can make, as one line per rule with its reason.

## Measuring a change

- Compare current and candidate on the same tasks, harness, tools, budget, and resource and time limits, on each model the prompt targets; for some models, limits on memory, CPU, or time alone can move a score by several points. Before the first run, write down the metric and which result leads to which decision, and grade without knowing which variant produced an output.
- Repeat enough to separate effect from noise and report the spread. Three results per variant in all cannot show a difference at the 5% level: even when every run of one beats every run of the other, an exact two-sided rank test gives p = 0.1. Four per variant is the least that can (p = 0.03).
- A comparison says nothing about text that its tasks never needed. Check in the transcript that the text under test was loaded, and judge the rest on its own merits, not by that result.
- Keep known-good and known-bad cases per maintained prompt or skill, and remove text that does not beat a baseline without it on the cases that exercise it.
- Test skill descriptions with requests that should and should not trigger them, including near-misses, and hold some back from tuning.
- Start each run from a fresh environment, without git history, caches, or output from earlier runs, and block the agent's routes to the expected answers and the grader. Give each task a reference solution that passes every grader, treat a task that every run fails as a suspect task or grader first, and grade the end state rather than the route taken.
- A model judge is a different model from the one under test, scores one yes-or-no criterion at a time, is run again with the order of a pair swapped, and reports a failure to grade instead of a score.
- Calibrate every grader against known-good and known-bad outputs (authoring-agent grades and model-judge agreement are signals, not proof), and keep tests, fixtures, and graders outside what an optimizing agent can write.

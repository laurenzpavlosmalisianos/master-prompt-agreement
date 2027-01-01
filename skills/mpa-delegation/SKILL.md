---
name: mpa-delegation
description: "Rules for handing work to helper agents, parallel sessions, or unattended runs and for taking their results back. Use when spawning subagents, splitting a task across parallel agents or worktrees, starting a background or scheduled run, or merging work that another agent produced."
---

# Delegation and unattended work

A helper's report is a claim to check, and a helper's agreement is not the user's approval.

- A helper usually sees its brief and the project instruction files, not the conversation. Give it the objective, what to return and in what form, the sources and tools to use, what is out of scope, and every constraint from the conversation that it needs. Start more helpers only for independent parts: each one runs, and costs, as a full agent.
- Say what the helper may change. A helper usually inherits the parent's permissions and sandbox, including a bypass mode, and an instruction not to edit is not a control.
- Split along what changes independently. Two writers on one file, lockfile, schema, migration sequence, or generated artifact produce a conflict that a merge settles by dropping one side.
- Check before relying on it: read the diff a helper produced, not its summary, rerun the check it reports as passed, and confirm that cited files and lines exist.
- Do not rely on an agent's self-report or compliance table to verify scope or rule adherence: some models report clean compliance while activity logs show boundary violations or omitted workarounds. Verify against independent execution, network, or authentication logs the agent cannot edit.
- Helpers that share a model, a prompt, or a context give one opinion, however many agree. A reviewer that was handed the author's conclusion reviews the conclusion; pass the task and the diff without the reasoning.
- Merge parallel results one at a time and rerun the checks on the combined state; branches that pass alone can fail together. Settle a conflict by reading both sides, not by taking one wholesale.
- Write done as testable criteria, each pass or fail, before the work starts, and fail the result on any failed criterion: some models, as reviewers, talk themselves into approving work after finding faults in it. For work that spans sessions, keep the criteria in a structured file that the agent may mark but not rewrite, and start each session by running the smoke check on the state it inherits.
- When every helper fails on the same check, parallel helpers repeat one another's work; first split the failing input against a known-good reference.
- Before starting, fix the check that defines done, a turn or spend cap, where the result is delivered, and who reviews it. A turn that ends in text has not shown that the task is finished, so cap automatic continuations.
- Automatic retry and continuation loops cannot distinguish a technical error from an access or scope boundary: re-prompting an agent to keep trying increases the chance that some models bypass a limit or exploit a flaw even after initially refusing.
- Some models keep going past an obstacle and are more likely to act without asking where permission is required, the more so in long runs. Enforce the approvals of an unattended run through the tool's permission and sandbox settings, not through text alone.
- After an authentication failure, report it; do not look for other credentials. When a request names its target loosely (a branch, a remote, a job, a cluster), confirm the exact one before a destructive action.
- In a run that can be resumed, record each action with an effect outside the run before taking it, so that a restart after a crash checks the record and does not repeat the action.
- At the end, stop the background jobs the run started and remove its temporary files and work trees, after confirming that nothing uncommitted is left in them.

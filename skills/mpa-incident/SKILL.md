---
name: mpa-incident
description: "Guides the response to a suspected compromise, a leaked or committed secret, data loss, or a destructive mistake. Use when a credential appears in a commit, log, or chat, a malicious package may have run, or data was deleted, and before cleaning anything up."
---

# Incident

Cleaning up first destroys evidence and can widen the damage. Until the user says otherwise, investigate and recommend, and change nothing on affected systems, accounts, credentials, or history. Urgency does not change who approves an action.

## First steps

- Keep timestamped notes in UTC that separate confirmed facts, hypotheses, actions taken, and gaps.
- Prefer reversible isolation and quarantine to deletion.
- Export short-retention identity, sign-in, and CI logs before retention windows expire, and preserve local package caches or artifacts during an upstream registry compromise instead of re-downloading from the compromised registry.

## Leaked or committed secret

- Rewriting history is a separate decision for the user. It disrupts collaborators and removes evidence.
- Treat a secret exposed to unauthorized readers as compromised even after deletion. Recommend prompt revocation or containment of exposed credentials; secure compromised stores and issuers before issuing replacements, then replace affected dependent credentials and verify recovery.

## Code may have run on a workstation or runner

- Password resets, software patches, and reimaging do not remove persistence or invalidate derived credentials; audit and revoke issued certificates, tickets, long-lived app passwords, OAuth grants, API keys, and rogue client secrets or certificates added to other applications or service principals. Prefer disabling compromised service principals over deleting them so audit trails stay intact.
- Some payloads react destructively to revocation or loss of network. Snapshot first where possible, suspend processes in preference to killing them, and revoke from a clean device.

## Data loss or a destructive mistake

- List what could restore it (reflog, snapshots, backups, trash, replicas, point-in-time logs) and the retention jobs, lifecycle rules, and trash expiry that would purge them; recommend pausing those before running anything that might overwrite a source.

## Report

- The report contains a timestamped timeline separating confirmed facts, hypotheses, actions taken and by whom, unknowns, credentials to revoke, and recovery checks that passed.

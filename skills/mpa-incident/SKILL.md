---
name: mpa-incident
description: "Guides the response to a suspected compromise, a leaked or committed secret, data loss, or a destructive mistake. Use when a credential appears in a commit, log, or chat, a malicious package may have run, or data was deleted, and before cleaning anything up."
---

# Incident

Cleaning up first destroys evidence and can widen the damage. Until the user says otherwise, investigate and recommend, and change nothing on affected systems, accounts, credentials, or history. Urgency does not change who approves an action.

## First steps

- Keep timestamped notes in UTC that separate confirmed facts, hypotheses, actions taken, and gaps.
- Prefer reversible isolation and quarantine to deletion.
- Identify short-retention identity, sign-in, and CI logs early and recommend preserving restricted copies before expiry. During a registry compromise, preserve local caches, lockfiles, downloaded artifacts, and their digests as evidence instead of replacing them with fresh downloads.

## Leaked or committed secret

- Rewriting history is a separate decision for the user. It disrupts collaborators and removes evidence.
- Treat a secret exposed to unauthorized readers as compromised even after deletion. Recommend prompt revocation or containment of exposed credentials; secure compromised stores and issuers before issuing replacements, then replace affected dependent credentials and verify recovery.

## Code may have run on a workstation or runner

- After a password reset, patch, or reimage, check for surviving sessions, tickets, certificates, application passwords, OAuth grants, API keys, and credentials added to other identities. Recommend revocation where supported and containment until remaining credentials expire, and prefer reversible suspension of compromised service identities while preserving evidence and checking dependent services.
- Some payloads react destructively to revocation or loss of network. Snapshot first where possible, suspend processes in preference to killing them, and revoke from a clean device.

## Data loss or a destructive mistake

- List what could restore it (reflog, snapshots, backups, trash, replicas, point-in-time logs) and the retention jobs, lifecycle rules, and trash expiry that would purge them; recommend pausing those before running anything that might overwrite a source.

## Report

- The report contains a timestamped timeline separating confirmed facts, hypotheses, actions taken and by whom, unknowns, credentials to revoke, and recovery checks that passed.

---
name: mpa-ci-pipeline
description: "Checks for CI/CD pipelines and container image builds. Use when changing workflow files, triggers, token permissions, runners, OIDC trust, caches, artifacts, release or publish jobs, a Dockerfile or Containerfile, downloaded installers, image layers, or build secrets."
---

# CI/CD pipeline

Default token permissions, trigger semantics, OIDC claims, and cache isolation differ by platform. Where a decision turns on one of them, check the platform's current official documentation; for GitHub Actions, `mpa-github-actions`, if installed, holds the recent changes.

## Untrusted input

- Chained workflows are a trust boundary: a low-privilege workflow can influence a privileged one through artifacts, caches, outputs, names, and status.
- Treat dependency installation, imports, package scripts, build backends, documentation rendering, validation, and preview configuration from an untrusted change as code execution, even when the workflow is unchanged. Isolate these workers from secrets, trusted write access, and privileged cloud identities, and check what configuration the repository can override.
- Treat files and outputs from a job that runs untrusted code as attacker-controlled, including those collected after failure or cancellation and diagnostics or error output returned to submitters. Check what always-run steps upload, publish, or pass to privileged jobs. Restricted network access does not prevent disclosure through those channels.

## Identity and pinning

- Default the workflow token to read-only and grant write access per job. Keep publishing, signing, and cloud credentials in protected environments available only to approved release jobs, and give trusted preview deployment jobs separate, limited credentials. Keep untrusted code out of privileged jobs and their runners and workspaces.
- Require independent approval before publishing. Restrict signing and publishing authority to the approved job, workflow, and release refs. Verify how many approvals the platform actually requires, who can approve their own deployment, and who can bypass the gate. For tag-based releases, protect tag creation, updates, and deletion, and verify in a trusted workflow that the tagged commit is reachable from the protected release branch and is the revision approved for publication. Publish attestations or build provenance alone do not establish source review.
- Do not auto-sign unreviewed commits, and verify that signing tools do not evaluate or execute untrusted input while signing. A valid signature proves key possession, not human review, and loses trust once the key is exposed.
- Prefer short-lived OIDC federation to stored cloud, registry, or publishing secrets. Keep approval and release-ref protections when enabling trusted publishing, check every independently accepted trust policy (when several trust configurations match one publishing identity, each grants on its own; they do not narrow one another), and revoke obsolete publishing tokens after verifying the migration.
- Anyone who can edit a workflow file can exfiltrate every secret it reaches. Protect workflow files with required review, and hold bot and automation accounts to the same branch protection and review as people: a bot that can push to a default or release branch, or change a workflow that reaches publishing secrets, is the shortest path to them. Check the effective rules for each actor, including administrators and automation, for direct pushes, bypass rights, required reviews, and status checks, and trace which trusted workflows an accepted change can trigger.
- Restrict who can register self-hosted runners or assign them to runner groups, and limit which repositories and workflows can schedule privileged jobs on them. Use clean, isolated runners for untrusted execution, and rebuild a previously exposed host before returning it to trusted work.
- Pin third-party actions, reusable workflows, setup tools, and runner images to a commit or digest, or through the platform's dependency lockfile where it has one; a tag can move. A commit pin does not cover the actions, images, or downloads the pinned action pulls in.
- Disable automatic runtime self-updates of rules, templates, scanners, or tools inside CI jobs and investigations; treat them as pinned supply-chain inputs rather than pulling unreviewed code during a run.
- For each cache, check who can write and read it. A step whose cache or artifact a lower-trust job can read holds no secrets.

## Artifacts and claims

- Bind each release artifact to its source revision, workflow identity, and an immutable digest.
- Set retention and access on logs and artifacts to avoid leaking secrets or personal data.
- Treat job logs as a disclosure channel even with restricted egress: transformed secrets can evade masking. Require independent review of pipeline scripts and changes to redaction rules, and check who can read the resulting logs.

## Container images

- Pipe-to-shell installers, added package repositories, and downloaded archives are supply-chain inputs: pin versions and verify checksums or signatures.
- Use the builder's secret or SSH mount, then confirm the secret is absent from the final image, its history, the build cache, and the logs.
- Inspect the built image's configuration, history, and layers, not only the Containerfile; a clean build does not show what the image contains.

---
name: mpa-infrastructure-as-code
description: "Terraform and OpenTofu release changes through Terraform 1.17 and OpenTofu 1.13 and checks that are easy to miss. Use for any work on Terraform, OpenTofu, Pulumi, CloudFormation, or CDK source, state, IAM, plans, or a tool upgrade."
---

# Infrastructure as code

Current to Terraform 1.17.3 and OpenTofu 1.13.14. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://developer.hashicorp.com/terraform/language/upgrade-guides, https://opentofu.org/blog/, https://github.com/opentofu/opentofu/releases) before relying on this file.

## What a command does

- These change real state, which takes effect outside the repository: apply, deploy, destroy, import, move, state removal or edit, forced unlock, refresh-only update, backend migration, and direct provider actions. Applying a saved plan is the change and usually runs without a further prompt.

## What to inspect

- Read the evaluated output. For synthesized or transformed templates, review the processed result and the identity that runs the transform.

## Plans and drift

- Confirm the plan belongs to the intended workspace, account, region, variables, and source revision; reject unrelated drift. A successful plan does not guarantee a successful apply.
- A plan made with `-refresh=false` or with `-minimal-refresh` (Terraform 1.17+, which refreshes only resources that already have planned changes) does not show drift on the rest. Do not take it as a drift check, and do not use either across a provider upgrade.
- Module `source` and `version` (Terraform 1.15+, OpenTofu 1.8+) and provider requirements (Terraform 1.17+) may reference locals and variables, so the code a plan runs can depend on variable values. In Terraform such a variable is declared with `const = true`. Review the resolved versions in the lock file and the module manifest, not only the configuration.
- Name the rollback, repair, or import path before a destroy or replace, and confirm recovery for stateful stores.
- `lifecycle { destroy = false }` (Terraform 1.16+, OpenTofu 1.12+) is not a guard like `prevent_destroy`: a destroy or replace then removes the object from state and leaves it running, unmanaged and still billed, and a replace creates a second one beside it.
- An upgrade can change a plan without any change in the configuration. From OpenTofu 1.12 `replace_triggered_by` also fires when the referenced resource is replaced, not only when it is updated. From OpenTofu 1.13 `base64gzip` returns different bytes for the same input, so resources that take its result, such as instance user data, show an update or a replace.

## State and secrets

- State files, saved plans, previews, and stack exports hold secrets and resource attributes; keep them out of source control and public artifacts.
- `sensitive` only redacts display; Terraform and OpenTofu still store the value in plain text in state and plan files, so protect the state with backend access control and with encryption at rest or OpenTofu state encryption (1.7+). Ephemeral values (Terraform 1.10+, OpenTofu 1.11+) and write-only arguments (Terraform 1.11+, OpenTofu 1.11+) stay out of state and plans, with two exceptions: OpenTofu 1.11 writes ephemeral resources into a saved plan (1.12 does not), and a `store` block in `terraform_data` (Terraform 1.16+) copies its input into state on purpose. Check logs and command output separately.
- The deployment identity does not need every permission the tool can grant, and neither do the resources it creates.
- Trace which other identities a workload can impersonate, issue credentials for, or control through group membership and cross-account roles; remove unnecessary paths to higher privileges and restrict required delegation to named identities and scopes.
- Isolate public demo and staging environments completely from production and internal networks, credentials, and backup stores.
- Require OpenTofu 1.13.14 or 1.12.16, or a newer patch on the same branch. During early evaluation, remotely installed modules can read only files in their package and `fileset()` is disabled; the original restriction in 1.13.12 and 1.12.14 needs both follow-up fixes for symlink and path bypasses (GHSA-3mc8-9hxh-qf8w and GHSA-9jm2-7fph-28cr).
- Trust the local configuration and referenced local files before `tofu init`, and review newly installed packages before running another command that uses them; normal evaluation retains filesystem access. If an immediate upgrade is impossible, review every direct and transitive module before `tofu init` and pin remote packages by commit or digest.
- OpenTofu 1.13.11 and 1.12.13 check the bastion of a provisioner's `ssh` connection against `bastion_host_key`; before, `host_key` was used for the bastion in its place. A connection with a bastion that sets only `host_key` needs `bastion_host_key` with the same value before the upgrade.
- Module and provider installation trusts the registries and git hosts it contacts. Fixes for hostile ones: Terraform 1.16.6 and 1.17.0 (CVE-2026-78669, HTTP/2 resource exhaustion); OpenTofu 1.12.3 (a crafted git address reads an arbitrary file), 1.12.6 (credentials resent to the target of a redirect from an OCI registry), and 1.12.8 and 1.13.2 (CPU exhaustion during `tofu init`).

---
name: mpa-github-actions
description: "GitHub Actions changes through runner 2.339 and actions/checkout v7 and checks that are easy to miss: blocked triggers, runner images, cache and token rules, and lockfiles. Use for any work on GitHub Actions workflows, actions, runners, or OIDC trust, or on code that handles GitHub tokens."
---

# GitHub Actions

Current to GitHub Actions with runner 2.339.1 and `actions/checkout` v7.0.1. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://blog.github.com/changelog/?label=actions, https://github.com/actions/runner/releases, https://github.com/actions/checkout/releases) before relying on this file.

The entries hold for github.com; several do not apply to GitHub Enterprise Server.

## Triggers and runs

- `pull_request_target` is blocked by default in a public repository that has no Actions event policy allowing it; private and internal repositories are not affected. A blocked run fails with an annotation and executes nothing. Use `pull_request` where the job needs no secrets. Where the privileged trigger is needed, an administrator allows it in an event policy, which can name single workflow files: that is a settings change to ask for, not a workflow edit.
- `actions/checkout` v7, and the moving tag of every other supported major except v1, refuses a fork pull request's head or merge ref in `pull_request_target` and in `workflow_run` after a pull request event, unless the step sets `allow-unsafe-pr-checkout: true`. A step pinned to an older commit or patch tag keeps the old behaviour. The input does not make the checkout safe, and the refusal does not cover `git fetch` or `gh pr checkout` in a `run` step or other events such as `issue_comment`. Adding the input is the user's security decision.
- An ordinary same-repository pull request lacks the automatic fork-PR restrictions. `permissions: { contents: read }` limits `GITHUB_TOKEN`, while separately available repository and organization secrets retain their own access rules. Restrict actors and events in Actions policies where write access must not imply workflow execution, and protect release credentials as described in `mpa-ci-pipeline`.
- Runs that wait or never start: workflows on a pull request opened by `github-actions[bot]` wait for approval by someone with write access; a run in a public repository that GitHub holds as potentially malicious needs that approval from a web session; an actor or event rule under Actions policies blocks a run before it starts; and a run can be rerun 50 times at most.
- An `if:` with text outside `${{ }}` is a string and always true; the run carries an annotation for it.

## Runners

- `ubuntu-latest` is Ubuntu 26.04, `macos-latest` is macOS 26, and `windows-latest` is Windows Server 2025 with Visual Studio 2026; `macos-14` is retired. A build that broke without a commit points here. `ubuntu-24.04`, `macos-15`, and `windows-2022` keep the older images.
- Runners have no Node 20: JavaScript actions run on Node 24, no variable opts out, and an action still on `node20` needs a release with `runs.using: node24`. Self-hosted runners on ARM32 or on macOS 13.4 and older are unsupported.
- For Windows `config.cmd --runasservice` failures on runner 2.339.0, upgrade to 2.339.1 or newer. For `k8s-novolume` workspace copying regressions, upgrade container hooks to v0.9.1 or newer, bundled in runner image 2.339.1.

## Caches, tokens, and identity

- Installation tokens, the workflow's `GITHUB_TOKEN` included, are about 520 characters, not 40: `ghs_`, the app ID, and a signed token. Fixed-length checks, short columns, and redaction patterns written for the old shape miss or reject them; treat a token as an opaque string.
- `actions/checkout` persists its checkout token for later Git commands by default (in `.git/config` before v6, and in a separate file under `$RUNNER_TEMP` from v6 onward). Set `persist-credentials: false` whenever later steps do not push or fetch privately, especially when passing a custom `token` or a write-scoped `GITHUB_TOKEN`.
- The retention setting for artifacts and logs also deletes checks, workflow runs, and statuses, after 90 days at most in a public repository. Evidence that must outlive it is stored elsewhere.
- `cache-mode` (`read`, `write`, `write-only`, `none`) sets cache access per workflow or job. An event that someone without write access can trigger, such as `pull_request_target` or `issue_comment`, gets a read-only cache for the default branch, and its saves are skipped with a warning. Save from a `push` workflow; declaring `write` on such an event reopens cache poisoning.
- A new, renamed, or transferred repository puts immutable IDs into the OIDC `sub` claim (`repo:owner@id/name@id:...`), so a cloud trust policy written for `repo:owner/name:` does not match it. An older repository keeps the name form until it opts in. Read the claim before writing the policy.
- GitHub Apps workload federation (public preview) lets workflows in the owning organization authenticate as a private organization-owned app on supported REST endpoints. For an installation token, grant the job `id-token: write` and use `actions/create-github-app-token` v3.5.0 or newer with `client-id` and without `private-key`.
- Each app accepts up to 10 workload federation policies, matching the repository, top-level `workflow_ref`, branch, and allowed events; each caller of a reusable workflow needs its own policy. Constrain `job_workflow_ref` or `environment` where appropriate, protect the branch, and limit the app's installation permissions because a trusted workflow can request them independently of `GITHUB_TOKEN`. Remove a stored key secret only after all its consumers migrate.
- Workflow-log secret scanning is opt-in on GitHub Enterprise Cloud with Secret Protection or Advanced Security. It checks visible provider patterns on runs completed after enablement in repositories with secret scanning enabled; generic, custom, and AI-detected patterns are excluded. Private and internal repositories have a limit of 10 alerts per secret type per workflow, including closed alerts. Alerts leave exposed values in the logs; follow `mpa-incident` for recovery.

## Dependencies

- Workflow dependency lockfiles: `gh actions-lock`, from the `github/gh-actions-lock` extension, writes `.github/workflows/actions.lock`, which pins every action of an onboarded workflow, transitive ones included, so those need no SHA in the workflow file. Rerun it when a `uses:` line changes and never edit the file by hand. Not covered: a local `./` action, which runs whatever is checked out (an action it uses fails the job without a lockfile entry); the actions inside a called reusable workflow, which its own repository locks or pins; the reusable workflow call itself; runner and container images; and anything an action downloads.
- A `uses:` value that starts with `$/` names an action or reusable workflow in the workflow's own repository at the running commit, without a checkout and without a ref (runner 2.336.0 or newer; in an action's own manifest, 2.338.0). The running commit pins it, and the lockfile can cover the actions it uses, which it cannot for `./`; `gh actions-lock --migrate-local-actions` rewrites `./` references to it.

## Newer syntax

- `background`, `wait`, `wait-all`, `cancel`, and `parallel` run steps concurrently with separate logs; `timezone` sits beside a `cron` schedule; `deployment: false` uses an environment without creating a deployment; a service container takes `entrypoint` and `command`; `actions/upload-artifact` v7 with `archive: false` uploads without zipping (download with `actions/download-artifact` v8).

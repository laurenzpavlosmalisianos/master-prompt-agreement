# Changelog

## 9.7.0 - 2026-12-31

### Added

- `mpa-agent-inputs`: checks for immediate setup or diagnostic scripts in skills or documents, symbolic links in cloned repositories, and loopback-bound local MCP or tool HTTP servers.
- `mpa-ci-pipeline`: scoping repository and organization secrets to protected environments (separate from read-only workflow tokens and preview-build credentials), keeping approval gates with OIDC federation and trusted publishing, treating self-hosted runner registration and runner-group assignment as a secret boundary, and isolating untrusted import, documentation, and validation workers.
- `mpa-dependency-change`: vetting plugins and skills beyond directory rankings, install counts, and scanner badges; noting non-CVE advisories (vendor, GHSA, OVE), unpublished source fixes, and silent audit downgrades; and inspecting suspect installed packages statically without importing or executing them.
- `mpa-external-contribution`: leads for stealthy backdoors (unexplained encoded literals or opaque hashes in error strings or fixtures, unexpected reads or execution from shared temporary paths, and unrelated silencing of logging, error reporting, or checks).
- `mpa-github-actions`: notes on same-repository branch pull requests and `permissions: contents: read` scope paired with Actions Policies, GitHub Apps workload federation (public preview) for private organization-owned apps, and workflow-log secret scanning caveats.
- `mpa-incident`: exporting short-retention identity, sign-in, and CI logs early, preserving local package caches during upstream registry compromises, auditing and revoking derived credentials and rogue app secrets or certificates, and disabling compromised service principals rather than deleting them.
- `mpa-secure-coding`: fail-closed canonical path containment with separator boundaries, rejecting NUL bytes in identifiers, paths, and auth inputs, treating untrusted document/schema processors and ML model packages as code execution with scan-to-load integrity, binding multi-step and brokered auth sessions to the principal, domain-separating HMACs and signatures, keeping `Host`, `Origin`, and auth checks on loopback servers, and keeping secrets out of error output and readable logs.
- `mpa-web-frontend`: avoiding character or syntax blocklists for XSS in favour of context-aware encoding, parser-based sanitizers, nonce- or hash-based CSP, and Trusted Types, and isolating sensitive inputs with SRI and `script-src` without relying on `connect-src` alone against exfiltration.

### Changed

- The stack skills cover OpenSSH 10.7 (portable 10.7p1 and 10.7p2), OpenTofu 1.13.14, Hugo v0.173.2, Laravel 13.50.0, and Rust 1.101.0 and Cargo 1.101. The other versions on the coverage lines are unchanged.
- `mpa-cryptography`: updates OpenSSH 10.7 defaults (`ssh-keygen` ECDSA P-384, `ssh-mldsa87-p384`, `sk-ecdsa-sha2-nistp384`, PQ hybrid signature and P-384/P-521 non-PQ KEX preference) and breaking/hardening changes (`RequiredRSASize` on CA keys, algorithm allowlist erroring, `--with-experimental-ldns`, `%C`/`%j` `ControlPath` hash changes, `sftp-server` Linux `procfs` refusal, forwarded `ssh-agent` FIDO/PKCS#11 defaults, `ssh-keyscan -O json`), and notes Microsoft Edge (including WebView2) alongside Chrome for publicly trusted ECDSA P-256 CA distrust (checking public keys rather than signature algorithms).
- `mpa-hugo`: adds v0.173.0 changes (`errorf`/`erroridf` stopping execution, invalid `permalinks` `kind` failing builds, `translationKey`/`Page.TranslationKey` and `imaging.exif` deprecations) and deprecates root `enableInlineShortcodes` in v0.173.2.
- `mpa-php`: marks PHP 8.2 as end of life (8.2.37 was its final release) and adds Laravel 13.49.0 and 13.50.0 changes (including removal of `updateReturning()` from the Eloquent builder).
- `mpa-rust`: adds Cargo 1.101 (`profile.<name>.trim-paths`, `build.profile`, `install.profile`, `OUT_DIR` not leaking into `cargo run`, default `git` CLI fetches) and Rust 1.101 compatibility notes (`#[cfg]` on expressions, match-guard/nested-slice mutation, ZST C ABI compatibility, `std::vec::from_elem` deprecation, ambiguous tool-attribute vs attribute-macro names).

### Security

- `mpa-cryptography`: requires OpenSSH 10.7 (10.7p1 and 10.7p2) for the `-O proxy` client use-after-free, Kerberos ticket substitution, RSA/SHA-1 `SSH_BUG_SIGTYPE` bypass, and portable non-NULL password salt enforcement in `sys_auth_passwd()`.
- `mpa-hugo`: requires v0.173.2 or newer for sites building untrusted content, themes, or modules, covering v0.173.0 (GHSA-c5wr-hxc2-hqgj, GHSA-g5m6-2h97-7v27, GHSA-mgh4-2rw2-86rq, GHSA-xfhm-73hr-rg9c), v0.173.1 (`reflect` types, translation `call`, theme/per-language config and nested cache restrictions), and v0.173.2 (ESBuild input source-map read confinement and blocking themes from setting `enableInlineShortcodes`).
- `mpa-infrastructure-as-code`: raises the required OpenTofu releases to 1.13.14 and 1.12.16 (or newer on the same branch) for symlink and path bypasses during early evaluation in remote modules (GHSA-3mc8-9hxh-qf8w in 1.13.13/1.12.15 and GHSA-9jm2-7fph-28cr in 1.13.14/1.12.16).
- `mpa-php`: covers Laravel 13.49.0 and 13.50.0 security fixes (raw single numeric signed URL `expires`, remember-cookie password hash in session, encrypted `ShouldBeEncrypted` queued broadcasts, hidden class names in production JSON `404` responses, non-empty input/file validation collisions, `@class`/`@style`/`@method` and mail subcopy escaping, CSRF `except`/CORS query-string matching, `URL::current()` leading slashes, and literal `Str::isUrl()` protocol matching).

## 9.6.0 - 2026-12-21

### Added

- `mpa-swift`: Model Context Protocol Swift SDK 1.0.0 coverage, including platform requirements, migration from 0.12, schema validation, client and server defaults, request-state protection, and tool approval.
- `mpa-dependency-change`: checks for agent configuration changes during installation and upgrades, and for data disclosed by shared code indexes.
- `mpa-ci-pipeline`: checks for untrusted install and preview builds, failure-path outputs, and effective approval controls for signing and publishing.
- `mpa-secure-coding`: checks for protocol parsing differences (bare CR/LF and case-insensitive token vs case-sensitive parameter handling) and server-side requests to discovered or externally supplied destinations.
- `mpa-seo`: checks for crawler access, alternate representations, cache separation, publication dates, generated content, and measurements of search visibility.

### Changed

- The stack skills cover Model Context Protocol Swift SDK 1.0.0 (added to `mpa-swift` and `skills/README.md`), Hugo v0.172.4, and Gateway API v1.7.1. The other versions on the coverage lines are unchanged.
- `mpa-hugo`: checks redirect paths when upgrading sites with a non-root `baseURL`.

### Security

- `mpa-kubernetes`: covers Gateway API v1.7.1 protections for Experimental `ExternalAuth` response headers and forwarded request bodies.

## 9.5.0 - 2026-12-17

### Changed

- The stack skills cover TypeScript 7.1.2 and Node.js 26.15.1. The other versions on the coverage lines are unchanged.
- `mpa-javascript-typescript`: adds TypeScript 7.1.2 checks (content mappers with `--runExternalCode`, `--disableDynamicImportExtensionRewriting`, stricter distributive conditional types, ambient import-attribute declarations, and compiler API disposal and snapshot isolation) and Node.js 26.15.1 checks (`node:sqlite` permission-model enforcement and URI rejection, `urlToHttpOptions()` realm-checked `URL` option copying, and HTTP/2 resets before `END_STREAM`).

### Security

- `mpa-javascript-typescript`: raises the Node.js 26 minimum to 26.15.1 for V8 memory corruption in `JSON.parse()` (CVE-2026-143945); Node.js 24 and 22 are unaffected and remain at 24.24.0 and 22.24.0. Adds post-deployment runtime verification (`process.version` on running processes and image digests rather than `node --version` or the V8 version).

## 9.4.0 - 2026-12-17

### Added

- `mpa-ci-pipeline`: checking effective branch protection and bypass rules per actor and tracing triggered workflows; treating job logs as a disclosure channel even with restricted egress, requiring independent review of pipeline scripts and redaction changes, and checking log readership.
- `mpa-incident`: treating secrets exposed to unauthorized readers as compromised even after deletion, containing exposed credentials promptly, and securing compromised stores and issuers before rotating dependent credentials.
- `mpa-infrastructure-as-code`: tracing transitive workload-identity impersonation, credential-issuance, group, and cross-account paths and scoping required delegation to named identities.
- `mpa-kubernetes`: preventing workloads from taking node credentials through cloud instance metadata (on EC2, IMDSv2 with hop limit 1 where workloads do not need IMDS, restricting `hostNetwork` separately, scoping workload identities, and checking node dependencies before disabling metadata).
- `mpa-php`: binding MySQL SQL values with an explicit connection charset (`utf8mb4`), native prepared statements (`mysqli` or `PDO::ATTR_EMULATE_PREPARES => false` checking fallback), and updating external `libmysqlclient` separately; keeping request data out of `mail()`'s fifth argument and shell escaping in favour of `proc_open()` with an argument array (with Windows argument-parsing and batch-file caveats); and restricting `pm.status_path` while replacing or removing separately deployed `status.html` copies and treating status values as untrusted text.
- `mpa-secure-coding`: not authorizing sensitive actions from inbound sender addresses or passing SPF/DKIM/DMARC/ARC results alone; authenticating update metadata against an independent trusted root, verifying payloads against digests or signatures, rejecting unauthorized rollbacks and expired metadata, and isolating signing authority from distribution.
- `mpa-wordpress`: avoiding the dashboard and deploying a verified fixed package when plugin admin notices may contain injected scripts (using WP-CLI only when loaded code, including must-use plugins and drop-ins, is trusted), following `mpa-incident` and inspecting files and the database for persistence.

### Changed

- The stack skills cover PHP 8.6.1 and OpenTofu 1.13.12. `mpa-infrastructure-as-code` also links the official OpenTofu GitHub releases page in its coverage line. The other versions on the coverage lines are unchanged.

### Security

- `mpa-php`: the releases to require are 8.6.1, 8.5.14, 8.4.29, 8.3.38, and 8.2.37, addressing five critical flaws (including mysqlnd `gb18030` escaping CVE-2026-151070, legacy-charset shell escaping CVE-2026-128988, in-process Apache `mod_php` memory safety CVE-2026-151113 and CVE-2026-150630, and shared-OPcache JIT memory corruption CVE-2026-150691), plus PHP-FPM sample `status.html` XSS (CVE-2026-150387) and unbounded `DateTimeZone::getTransitions()` loops (CVE-2026-150739).
- `mpa-infrastructure-as-code`: the OpenTofu releases to require are 1.13.12 and 1.12.14 (or newer on the same branch), restricting remotely installed module packages during early evaluation to reading within their own package and disabling `fileset()` there (GHSA-6v8p-grxf-g7q5), alongside `go-getter` and Go security fixes.

## 9.3.0 - 2026-12-16

### Added

- `mpa-ci-pipeline`: independent approval and isolated credentials for publish jobs, tag protection with release-branch reachability and approved-revision checks for tag-based releases, and noting that publish attestations or build provenance alone do not establish source review.
- `mpa-dependency-change`: tracing direct and transitive dependency paths and reducing exposure for a reachable unpatched vulnerability while planning a maintained replacement, and requiring positive unaffected evidence plus advisory and compatibility checks before downgrading.
- `mpa-github-actions`: upgrading runner 2.339.0 to 2.339.1 or newer for Windows `config.cmd --runasservice` failures, and upgrading container hooks to v0.9.1 or newer (bundled in runner image 2.339.1) for `k8s-novolume` workspace copying regressions.
- `mpa-kubernetes`: Kubernetes 1.38.0 changes to OIDC RSA JWK key size limits (>4096 bits), kubelet env-file single-quote parsing, Windows committed-memory metrics, removed and locked feature gates, removed `kubectl` WebSocket env vars, GA `PodLevelResources`, `InPlacePodLevelResourcesVerticalScaling`, and `kuberc`, and removed `apidiscovery.k8s.io/v2beta1` Go types.
- `mpa-secure-coding`: rejecting CR and LF in single-line protocol command and header fields while preserving protocol framing and escaped log delimiters; trusting forwarding headers only from configured proxies with client-header stripping and topology-matched hop counts; authorizing resources and allowlisting signed proxy parameters with cache-key coverage; and binding development servers to loopback by default while keeping host and origin checks.

### Changed

- The stack skills cover Kubernetes 1.38.0, GitHub Actions runner 2.339.1, Laravel 13.48.0, and Swift 6.4.4. `mpa-php` and `mpa-swift` also link the official GitHub releases pages in their coverage lines. The other versions on the coverage lines are unchanged.

### Fixed

- `mpa-php`: Laravel 13's documented PHP support range now lists 8.3 to 8.6, and the 13.44.0 PHP 8.6 note refers to numeric validation of whitespace.

### Security

- `mpa-kubernetes`: the releases to require include Kubernetes 1.38.0 and client-go v0.38.0 alongside 1.37.4, 1.36.8, and 1.35.12 (1.38.0 carries both CVE-2026-124275 and CVE-2026-126533 fixes).

## 9.2.0 - 2026-12-14

### Added

- `mpa-agent-inputs`: a fetched page or document that asks the agent to add a git remote and push to it, revocable tokens per session, defences judged over many attempts, and what to store in agent memory.
- `mpa-agent-instructions`: fixed resource and time limits in a comparison, a fresh environment and a reference solution per task, end-state grading, rules for a model judge, and the shape of a tool written for agents.
- `mpa-apache-httpd`: the 2.4.72 changes to conditional requests, HTTP/2 negotiation, size directives, `SSLProtocol`, `SetEnvIfExpr`, `SetEnvFromFile`, and `AuthDigestShmemSize`.
- `mpa-ci-pipeline`: bot and automation accounts get the same branch protection and review as people.
- `mpa-delegation`: what a helper's brief holds, pass-or-fail done criteria, a criteria file that spans sessions, helpers that all fail on one check, no search for other credentials after an authentication failure, approvals of an unattended run enforced through permission and sandbox settings, and a resumable run recording each outside action before taking it.
- `mpa-hugo`: the v0.171.1, v0.171.2, and v0.172.3 limits on themes, content adapter paths, Org setup files, shortcode output and URLs, CSS imports, module mounts, and Windows junctions, and the v0.172 render hook URL changes.
- `mpa-review`: tests that exit successfully before their assertions, and production code that branches on test inputs.
- `mpa-wordpress`: remote plugin notices and feeds are fetched over HTTPS and escaped before they reach an admin screen; the WordPress 7.2 changes to the Abilities API, the Interactivity API, SQL modes, REST responses, and the `/random/` endpoint.
- `CONTRIBUTING.md`: the rule an agent most needs comes first in a skill.
- `README.md`: `Limits` states that skill triggering is not measured and that skill descriptions are checked by reading.

### Changed

- The stack skills cover Go 1.27.5, Python 3.15.3, Node.js 26.15.0, nginx stable 1.30.9 and mainline 1.31.11, Apache HTTP Server 2.4.72, Hugo v0.172.3, WordPress 7.2, Kubernetes 1.37.4, Laravel 13.46.0, and GitHub Actions runner 2.339.0. The other versions on the coverage lines are unchanged.
- `README.md` and `docs/runtimes.md` describe the OS sandbox of some runtimes, such as Claude Code, as a guard against mistakes, not a security boundary, and name deny rules on built-in tools, hooks that read the whole command, managed settings, and a container or virtual machine as the firm limits. `docs/runtimes.md` adds the Claude Code push commands that an `ask` rule misses, boundaries lost to compaction, where `autoMode` settings are read, and a link to the auto-mode configuration page.

### Security

- `mpa-go`: the releases to require are 1.27.5 and 1.26.12.
- `mpa-python`: the releases to require are 3.15.3 and 3.14.11 (and 3.13.18 on 3.13, which lacks the 3.15.3 and 3.14.11 fixes).
- `mpa-javascript-typescript`: the releases to require are Node.js 26.15.0, 24.24.0, and 22.24.0.
- `mpa-nginx`: the releases to require are 1.30.9 and 1.31.11.
- `mpa-apache-httpd`: the release to require is 2.4.72, which fixes a critical mod_http2 flaw and client certificate bypasses in mod_ssl.
- `mpa-hugo`: v0.172.3 strips control characters before checking URLs in shortcode output; a site building untrusted content or themes needs v0.172.3 or newer.
- `mpa-kubernetes`: the releases to require are 1.37.4, 1.36.8, and 1.35.12, and the matching client-go releases.
- `mpa-php`: Laravel 13.46.0 drops a malformed `X-Forwarded-Prefix` and closes an open redirect in `enforceSameOrigin()`.

## 9.1.1 - 2026-12-04

### Changed

- The repository's own tools need Python 3.11 or newer, and the Test and Hygiene commands ask uv for it.

## 9.1.0 - 2026-12-04

### Added

- `mpa-cryptography` (security): post-quantum migration and TLS changes, current to FIPS 203, 204, and 205, OpenSSL 4.1.1, OpenSSH 10.6 (portable 10.6p2), and Chrome Root Program Policy 1.8. It holds what to use, the six migration actions of the NSA in their order, hybrid key exchange in TLS and SSH with the settings that remove it without an error, certificate chains with authority keys on P-256, and the fixed-size fields that larger keys and signatures break.
- `mpa-github-actions` (infra): how GitHub Actions behaves now, current to runner 2.338.2 and `actions/checkout` v7.0.1: blocked and held runs, runner images, the cache, token, retention, and OIDC rules, workflow dependency lockfiles, and newer workflow syntax.
- `mpa-agent-instructions`: what to leave out of an instruction file, which is text that repeats the code and rules that a tool can enforce; naming a technique by its established name; and what a comparison with few runs can show.
- `mpa-web-frontend`: checks for the delay before the page responds to input, optimistic updates, the degraded page, flashing content, and plain HTTP URLs. `mpa-seo`: wording of links and headings, final HTTPS URLs, and content that loads only on a click or scroll. `mpa-review`: tests that pass without asserting, and deadlock, liveness, and linearizability checks for concurrent code. `mpa-secure-coding`: an authorization check that has nothing to check.
- Stack skill entries: post-quantum key exchange and the settings that turn it off in Go, Python, Node.js, PHP, rustls, nginx, and Apache HTTP Server; `fs.mkstemp()` in Node.js 26.14.0; Laravel for Rust in `mpa-rust` and Laravel for Go in `mpa-go`, each with its upgrade order, and in `mpa-php` the `laravel` command that the three frameworks share; the component order of a cluster upgrade in `mpa-kubernetes`; render hooks, template selection, `strings.Truncate`, and `images.Meta` in Hugo v0.171.
- `docs/runtimes.md` names the Codex setting for the skill listing budget and the Claude Code commands that report what each skill costs and which instructions are stale.
- Tests run the setup and update commands of `README.md` in a temporary project, and compare each coverage line with this changelog and with the catalogue.

### Changed

- Skills name versions, not dates. A coverage line holds the versions and the addresses of the release notes without a check date, and an entry names the version that contains a change or states the rule as it holds now: the release to require, the supported branches, the behaviour of a hosted service.
- The stack skills cover Node.js 26.14.0, Laravel 13.45.0, Hugo v0.171.0, Terraform 1.17.3, and OpenTofu 1.13.11. The other versions on the coverage lines are unchanged.
- The catalogue marks a stack skill by the words "release changes" in its row.
- Tests cap a skill file at 15,000 bytes, which stays under the 5,000 tokens that the Agent Skills format recommends for a body that loads on demand. The caps on the block, the template, and the descriptions, which load in every session, are unchanged.
- `mpa-ci-pipeline` no longer holds the workflow dependency lockfile entry, which is in `mpa-github-actions`.
- `mpa-apache-httpd` names `SSLCertificateFile` and `SSLOpenSSLConfCmd` among the directives a host sets.

### Fixed

- `tools/hygiene.py` reports a GitHub installation token in the format of an app ID and a signed token.

### Security

- `mpa-php`: Laravel 13.45.0 makes `TrustProxies` with `*` trust only the connecting address again, and its `dimensions` rule no longer passes an SVG upload unmeasured.
- `mpa-hugo`: v0.171.0 stops publishing a resource that has a role in its file name for every role.
- `mpa-infrastructure-as-code`: OpenTofu 1.13.11 and 1.12.13 check the bastion of an `ssh` connection against `bastion_host_key`.
- `mpa-cryptography`: the OpenSSL releases to require are 4.1.1, 4.0.4, and 3.5.10, and OpenSSH portable 10.6p2 closes a password authentication bypass on Linux with musl libc and PAM off.

## 9.0.1 - 2026-11-28

### Fixed

- The repository-clean test is skipped when the checkout is not its own git work tree, such as an unpacked release archive.

### Changed

- `docs/runtimes.md` no longer estimates the listing size of the catalogue against the 8,000-character fallback.

## 9.0.0 - 2026-11-28

Setup and update are file copies described in `README.md`. In a project set up with an earlier release, run the update commands once, delete the directories of the three retired skills (`mpa-release`, `mpa-containers`, `mpa-shell`), replace the cloud and pull request line in `## Approvals` by hand with the one in `templates/AGENTS.template.md` where it applies, and copy `mpa-delegation` if the project uses only `core`.

### Added

- `README.md` holds the commands that set up and update a project.
- `docs/runtimes.md` lists what keeps `AGENTS.md` or a skill from loading in each tool.
- `docs/runtimes.md` lists the user-level skill directory of each tool, for one copy of a stack skill per machine, with the limits of that route.
- `CONTRIBUTING.md` describes how the stack skills are refreshed.

### Changed

- `templates/block.md` holds the block with its two marker lines, and the marker names no version. `templates/AGENTS.template.md` starts at `## Approvals`.
- `tools/hygiene.py` reports local paths, mail addresses, IP addresses, private key headers, and token shapes, in files, staged content, and commit messages.
- The coverage line of each stack skill sends the agent to the release notes for a change the entries do not mention as well as for anything newer. `mpa-kubernetes` and `mpa-javascript-typescript` name addresses that list patch releases.
- `mpa-apache-httpd` and `mpa-nginx` name the patched release and the fixes that change what an agent writes or asks a host, in place of lists of single vulnerabilities.
- `mpa-delegation` moves from `agents` to `core`.
- `mpa-ci-pipeline` covers container image builds, `mpa-secure-coding` covers command strings built from data and secrets in command arguments, and `mpa-review` covers the test failures that block a release.
- Descriptions name only what their bodies cover, and name another skill only where matching the wrong one would lead to a harmful step.
- The Approvals template limits its cloud and pull request line to sessions that the user's request started and to replies about the session's own work.
- Tests cap each skill file at 7,000 bytes.
- `mpa-rust` is current to Rust 1.100.1.

### Removed

- `mpa.py` and `docs/cli.md`.
- `mpa-release`, `mpa-containers`, and `mpa-shell`. Their remaining lines are in `mpa-review`, `mpa-ci-pipeline`, and `mpa-secure-coding`.

### Fixed

- `mpa-php`: Laravel 13.44.0 is the first release that supports PHP 8.6. `mpa-infrastructure-as-code`: a Terraform variable used in a module `source` or `version` is declared with `const = true`.
- The 8.1.0 entry names Gateway API 1.5.

## 8.1.0 - 2026-11-27

Run `mpa.py update` once in each installed project. `update` leaves the `## Approvals` section alone, so add the new cloud and pull request line from `templates/AGENTS.template.md` by hand where it applies.

### Added

- `mpa-apache-httpd` (platforms): Apache HTTP Server releases 2.4.64 through 2.4.71, with the security fixes a site configuration can reach, how ETag, compression, and conditional requests behave, which directives `.htaccess` accepts, and when to ask the host.
- `mpa-nginx` (platforms): nginx release changes through stable 1.30.8 and mainline 1.31.10, with the changed proxy, header, and HTTP/2 defaults and the 2026 security fixes and the releases that hold them.
- `mpa-delegation` (agents bundle): what a helper agent may change, how to split and merge parallel work, checking a helper's result, not its summary, and the cap, check, and cleanup of an unattended run.
- A coverage line at the top of each stack skill: the versions it is current to, the date they were checked, and the official release notes to read for anything newer or not listed; the entries are the changes that are easy to miss, not the full release notes. The stack skills cover Python 3.15.2; TypeScript 7.0.2 and Node.js 26.13.1; Go 1.27.4; Rust 1.100.0 and Cargo 1.100; Swift 6.4.3; PHP 8.6.0 and Laravel 13.44.1; Hugo v0.170.1; WordPress 7.1.5; Apache HTTP Server 2.4.71; nginx stable 1.30.8 and mainline 1.31.10; Kubernetes 1.37.3 and Gateway API v1.7.0; Terraform 1.17.2 and OpenTofu 1.13.10; and Model Context Protocol revision 2026-07-28.
- Release entries in the stack skills: Model Context Protocol 2026-07-28; TypeScript 6.0 and 7.0; Node.js 25 and 26; Python 3.15; Go 1.27; Rust 1.99 and 1.100 with Cargo 1.99 and 1.100; Swift 6, 6.3, and 6.4; PHP 8.6 and Laravel 13; the Hugo security defaults and escaping changes and the releases that set them; WordPress 6.9 abilities; Kubernetes 1.33 to 1.37 with Gateway API 1.5, 1.6, and 1.7; Terraform 1.15 to 1.17 with OpenTofu 1.12 and 1.13; the security releases of Node.js, Python, Go, PHP, WordPress, Terraform, and OpenTofu up to 2026-11-27; the GitHub workflow dependency lockfile in `mpa-ci-pipeline`.
- `--runtime copilot` and `--runtime gemini` as names for `agents`. With `gemini`, `init` notes that Gemini CLI reads `AGENTS.md` only when its `context.fileName` setting lists it.

### Changed

- The working agreement has two rules, `Approvals` and `Checks`, in 1,045 bytes. The Approvals section outranks any skill; when a yes is needed, the work that stands without it is finished first and the exact action is asked for; a headless or scheduled run skips the action and what needs it and reports both. `Checks` asks for the checks that cover the change to run before work is reported done, forbids weakening, skipping, or working around a check, a hook, or a denial, and asks which checks ran, what they showed, what went unchecked, and what remains.
- The Approvals template names agent files by kind (instruction, skill, hook, permission, and tool or MCP configuration files), not by path, so files the list did not name, such as `REVIEW.md` and `.github/prompts/`, need a yes as well.
- The Approvals template lets a cloud or pull request session that the user started to deliver through its own branch or pull request commit, push that branch without rewriting its pushed history, and comment on that pull request without asking; every other push still needs a yes.
- The 29 skills of 8.0.0 are shorter and keep the release entries and the checks that change what an agent does. Descriptions no longer ask for a second skill alongside and name only what the body covers. `mpa-review` keeps how far to follow a change, whether its tests can fail, and refuting a finding before reporting it; `mpa-dependency-change` keeps the checks for package names that do not exist and for editor extensions and agent plugins.
- `mpa-hugo`, `mpa-infrastructure-as-code`, and `mpa-web-frontend` set no approval rule of their own; the Approvals section decides what needs a yes.
- `check` reports on the files this tool installs and on what stops them from loading. `docs/runtimes.md` is shorter and covers GitHub Copilot and Gemini CLI.

### Removed

- Skill lines that do not change what an agent does, and the paragraphs that told agents to check current official documentation, which the coverage line replaces.
- The notes of `check` about other tools' instruction files, rule folders, and settings, the combined size along a folder chain, and the count of skill directories without the `mpa-` prefix. The note for `AGENTS.md` files in subdirectories stays.
- `docs/external-skills.md`.

### Fixed

- `mpa-hugo`: on v0.166+ keep the default `security.http.urls`. `mpa-infrastructure-as-code`: `sensitive` values are stored in plain text in state and plans. `mpa-kubernetes`: attachment to a Gateway across namespaces uses `allowedRoutes`, not `ReferenceGrant`. `mpa-wordpress`: `wp-config.php` permissions match how PHP runs. `mpa-external-contribution`: a tag is an immutable version only where the host locks it.
- `mpa.py` recognizes section headings that are indented, separated by a tab, or closed with `#` characters; treats block markers inside code fences as text; keeps an `AGENTS.md` above 32 KiB that `init` does not change, with a note; reports files with index conflicts as conflicted; and stops at symbolic link loops with a message, not a traceback.
- `init --help` and the README name `CLAUDE.md`, `.claude/CLAUDE.md`, and `.claude/settings.json` as the files that select `claude`.

### Security

- `mpa.py` opens files without following a final symbolic link and refuses anything that is not a regular file.
- `SECURITY.md` adds `REVIEW.md`, `.vscode/mcp.json`, `.github/hooks/`, and `.github/prompts/` to the files that direct agents.

## 8.0.0 - 2026-11-24

The working-agreement block shrinks to three rules (`Approvals`, `Blocks`, `Evidence`), default `init` writes a single `.agents/skills/` copy unless Claude Code is selected or detected, and `--preset` and `--state` are removed. Run `mpa.py update` once in each installed project to update the managed block and installed `mpa-*` skills.

### Added

- Dedicated flat platform skills `mpa-hugo` and `mpa-wordpress`.
- `--runtime agents` (fresh-project default) and `--runtime antigravity` (alias for `.agents/skills/`).
- Separate browsing categories and installable bundles: `security` splits into `security`, `agents`, and `data`, while `languages` and `platforms` are individual-only pick-lists. `update --add-skill` and `--remove-skill` now accept installable bundle names as well as space-separated, comma-separated, and repeated flags.
- `docs/cli.md` as the single-home CLI reference, and `docs/external-skills.md` listing vetted first-party additive companion repositories (`GoogleChrome/modern-web-guidance-src` and `cloudflare/security-audit-skill`) with pinning and vetting guidance.
- `mpa.py check` runtime-aligned notes: root `GEMINI.md` and `.agents/rules`, missing `SKILL.md` errors, nested `AGENTS.md`/`AGENTS.override.md` ancestor-chain size notes, 24,000-byte single-file notes for `GEMINI.md` and nested `AGENTS.md`, per-directory 8,000-character `mpa-*` startup listing notes, dual-directory overlap and set-drift notes, and non-`mpa-*` skill directory counts.
- Skill guidance updates across `mpa-agent-instructions`, `mpa-review`, `mpa-root-cause`, `mpa-swift`, `mpa-php`, `mpa-secure-coding`, `mpa-agent-inputs`, `mpa-javascript-typescript`, `mpa-go`, `mpa-kubernetes`, and `mpa-database`.
- `CONTRIBUTING.md`: frontier-model non-redundancy bar, first-party vendor link admission rules, and a fresh-context diff-audit checklist.

### Changed

- `templates/block.md` (`8.0.0`): trimmed to three rules (`Approvals`, `Blocks`, `Evidence`), folding unfinished-work handoff and one-line `Constraints` proposals into `Evidence`.
- `templates/AGENTS.template.md`: moved `## Approvals` directly beneath the managed block, narrowed external-disclosure wording to project code, secrets, or user data, grouped protected agent files by category with examples across supported harnesses, and folded scope latitude into `## Constraints`.
- `mpa.py init`: resolves omitted `--runtime` from existing `mpa-*` skill directories, then committed Claude files (`CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/settings.json`), otherwise single-copy `agents` (with a note naming `--runtime claude`); writes `CLAUDE.md` only when `claude` is selected; inserts missing adopted sections directly after `<!-- mpa:end -->`.
- Skill catalogue and files: standardised all 29 YAML descriptions to double-quoted third-person strings up to 320 characters with directional contrast redirects, aligned workflow closing headings to `## Report`, replaced trailing `Related skill(s):` footers with inline citations, and updated `skills/README.md` to show category and install mode (`bundle` vs. `individual`).
- `docs/runtimes.md`: replaced managed `--preset` documentation with copy-paste starter snippets and native OS sandbox / permission-mode pointers, and moved CLI tables to `docs/cli.md`.
- Size caps: removed the repository-wide `SKILLS_CAP` total in favour of the per-skill 5,000-byte cap and per-project startup listing notes in `mpa.py check`.

### Removed

- `--preset` and `templates/presets/*` (`.claude/settings.json`, `.codex/rules/mpa.rules`, `.codex/config.toml`).
- `--state`, `templates/TODO.md`, `.gitignore` mutation, the `Notes` rule in `templates/block.md`, and `## Code latitude` as a standalone heading.
- Bulk `languages` install group, `docs/migrating-from-v6.md`, legacy v6/v7.0 compatibility checks, placeholder-comment and empty-command notes in `mpa.py check`, and deprecated Gemini CLI references.

### Fixed

- `mpa.py`: breadth-first nested instruction discovery (finding shallow files before the 2,000-directory limit), consistent dual `CLAUDE.md` and `.claude/CLAUDE.md` inspection, separate nested `GEMINI.md` reporting, skipping symlinked nested instruction files during size checks, leading UTF-8 BOM handling, segment-aware `claudeMdExcludes` matching, and per-item error isolation in `check`.
- Skill accuracy fixes across `mpa-python`, `mpa-php`, `mpa-kubernetes`, `mpa-secure-coding`, and `mpa-rust`.
- `tools/hygiene.py`: IPv4 detection after `=`, non-git `.git` pruning and POSIX paths, CRLF scissors lines, and CLI mode conflict validation.

### Security

- `mpa.py check` runs zero `git` subprocesses, removing `.git/config` exposure during read-only checks.
- `tools/hygiene.py`: upgraded link validation to full-token parsing with exact HTTPS repository root allowlisting for `docs/external-skills.md`, rejecting quote, backtick, userinfo, port, query, fragment, and path-traversal bypasses.

## 7.2.0 - 2026-11-16

The block is unchanged. Run `mpa.py update` to install the revised skills; until then `check` reports them as different from the shipped text.

### Added

- `mpa-agent-instructions`: check that a skill loaded before rewriting it; compare with a run without the skill or instruction and remove text that does not improve on it; measure a cost cut with task success and count helper and judge calls; enable only the tools and servers the project uses; promote a pattern from chats or traces only after it recurs across tasks; remove notes the repository no longer matches.
- `mpa-security-audit`: hardening notes, with no severity, for a missing extra safeguard behind a control that already stops the attack.

### Changed

- `mpa-security-audit`: weakening a control ranks below bypassing the same boundary; permitted actions affecting only the actor are not exploitability.
- `mpa-agent-instructions`: every grader, not only a model-based judge, is calibrated against known-good and known-bad outputs.
- `mpa-web-frontend`: a purely additive feature may drop out unsupported, and needed behaviour gets a tested fallback; origin trials, flagged features, and relying on a single-engine feature need approval; a clean automated audit is not conformance; shorter wording elsewhere.

### Removed

- `mpa-web-frontend`: the unversioned claim that `target="_blank"` implies `noopener`.

## 7.1.0 - 2026-11-14

The block text changes. Run `mpa.py update` once in each installed project; until then `check` reports the block as older. In a project whose Approvals section lists only pushes to the default branch, a push of another branch now needs a yes; add a line under "No approval needed" to allow it.

### Changed

- The working agreement: an action that the Approvals section does not list needs a yes only when it takes effect outside the repository or is hard to reverse; a blocked action may be put to the user unless the user already said no; the report names what went unchecked; an absent `TODO.md` is not created.
- The Approvals template asks before every push, not only a push to the default branch, and allows commands that change nothing outside the repository in place of the commands listed under Commands. It also asks before discarding uncommitted changes, sending code or data to an external service, changing `.agents/` or `.mcp.json`, and committing when the request did not ask for a commit. Adoption adds a missing `## Code latitude` section.
- `.codex/rules/mpa.rules` is managed: `update` replaces it and `check` reports a difference. A file that is the one from 7.0.0, or that starts with the `# Managed by mpa.py` line, is replaced; any other content is refused until it moves to another `.rules` file in that directory or `--force` is passed.
- The presets ask before `git push --delete`, `-d`, and a `:branch` refspec (Claude Code), `pip uninstall`, `gh pr create`, `gh gist create`, `gh release delete`, `gh secret set`, and `gh workflow run`.
- The block carries its own version, so a release that leaves the block unchanged does not make `check` report it.
- git finds the project's repository itself, so its ownership check, `GIT_CEILING_DIRECTORIES`, and filesystem boundaries apply.
- The `## Guides` section describes where the guides are and how to choose one.
- `check` notes a missing `CLAUDE.md` where Claude Code is set up, and no longer notes a missing `## Guides` section.
- `init` notes each existing file it changes that git cannot restore.

### Fixed

- Skills, presets, and comparisons accept CRLF line endings; the repository sets LF line endings in `.gitattributes`.
- The `CLAUDE.md` import is found after a code fence or an HTML comment, and headings inside an HTML comment are not sections.
- The overlap between allow and ask rules covers a trailing ` *` that also matches the bare command.
- `claudeMdExcludes` is checked against the active Claude file only, with forward slashes.
- `mpa-php` compares secrets with `hash_equals()`; `mpa-database` keeps SQL keywords out of parameters.

## 7.0.0 - 2026-11-13

Projects set up with 6.x follow `docs/migrating-from-v6.md`. There is no automatic conversion.

### Added

- `mpa.py` with `init`, `update`, and `check`. Without `--write` it prints its plan and changes nothing.
- A marked "Working agreement" block in `AGENTS.md` that carries the version.
- Project facts in `AGENTS.md`: Project, Commands, Approvals, Code latitude, Constraints.
- A `CLAUDE.md` that imports `AGENTS.md`.
- Task guides as Agent Skills under `.claude/skills/mpa-*` and `.agents/skills/mpa-*`, in the groups core, security, infra, web, and languages.
- Permission presets for Claude Code (`.claude/settings.json`) and Codex (`.codex/config.toml`, `.codex/rules/mpa.rules`).
- `--state local|tracked|none` for `TODO.md`. The default keeps it out of git.
- `tools/hygiene.py`, which checks repository files, staged content, and commit messages for secrets, local data, links, and working files.

### Changed

- Python 3.10 or newer is required. Only the standard library is used.
- Setup in a project with an existing `AGENTS.md`, `CLAUDE.md`, or `.claude/settings.json` adds to those files and keeps their content.
- A project needs no access to a checkout of this repository at run time.
- `TODO.md` has no header fields or counters.
- There is one version number.

### Removed

- `STATEMENT_OF_WORK.md`, `AGENT_PROJECT.md`, `AGENT_ENTRYPOINT.md`, `PROJECT_INPUT.json`, `PROJECT_INSTANCE.json`, and the annex files.
- `master_service_agreement.md`, `runtime/`, `task_orders/`, `practice_guides/`, `conformance/`, `integrations/`, `examples/`, and `scripts/`.
- Transactional setup, refresh, recovery, backout bundles, and the `.mpa-bootstrap*` files.
- Source and review state templates and their scripts.
- Runtime wrapper skills and `.claude/agents` templates.
- The `DECISIONS.md` template. Lasting choices are lines under `## Constraints` in `AGENTS.md`.

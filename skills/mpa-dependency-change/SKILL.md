---
name: mpa-dependency-change
description: "Checks for adding, upgrading, replacing, or patching a dependency, editor extension, MCP server, or agent plugin or skill. Use when installing a new package, changing a pinned version or lockfile, adding a registry, or handling a CVE or vulnerability advisory."
---

# Dependency change

If a suspicious package, install hook, or suggested recovery command has already run, stop and use the `mpa-incident` skill.

## Check the artifact that will be installed

- Confirm the package exists under that exact name, scope, and registry. Models produce plausible package names that do not exist, and attackers register them; do not resolve a missing import by installing the closest-looking name.
- Pin editor extensions, agent plugins, skills, and tool servers and disable unreviewed auto-updates. Check the publisher and compare the distributed artifact with its source, including activation hooks, vendored code, and binaries; popularity and scanner badges do not establish trust.
- Registry metadata fields (author, homepage, source repository) are self-asserted; verify the exact package name and publisher from the upstream project itself, not from the registry listing.
- Absence of install scripts, a clean CI run, or a short manual smoke test does not establish safety: malicious packages can omit install hooks and trigger on launch, after a delay, only outside CI or sandbox environments, or by fetching remote payloads or configuration at runtime.
- Before installing or upgrading an agent plugin, skill, or tool server, inspect the changes it proposes to user-level and project-level instructions, settings, permissions, and hooks. Compare both scopes afterwards, before starting the agent. Remove unapproved changes and grant only the tools and scope needed.
- Before sharing a code index, check the effective configuration, upload path, and stored fields. Disabling whole-file storage can still leave docstrings, signatures, decorators, and file paths in the index. Check who can query it, what reaches a model, and how retained data is removed.
- With public and private registries together, map each private name to its registry, or use an index policy that fails closed. Public fallback for a private name is the dependency-confusion path.
- A release that is hours old has had little time for a malicious publish to be noticed. Where the project has a minimum release age, an urgent fix goes through an explicit exception, not around the gate. Quarantine and minimum-release-age settings differ by registry, package manager, and version; check the current official documentation of the one in use before relying on either.

## Vulnerabilities and licences

- Check vendor and ecosystem advisories even without a CVE, and rank findings by affected version, reachability, exposure, and known exploitation rather than scanner severity or clean audit commands alone. Confirm a source fix exists in the published artifact, and inspect the resolved versions after automated remediation, including downgrades.
- Application call-graph reachability does not bound exposure in developer, CI, or agent environments where a shell or tool runtime can invoke installed CLI packages, helper binaries, or local services directly.
- Inspect a suspect installed package through its metadata and files without importing, activating, or executing it; inspection through the package's own tools can run its code.
- For a reachable vulnerability without a fix, identify every direct and transitive path and reduce exposure while planning a maintained replacement. Downgrade only with positive evidence that the target release is unaffected, after checking its other advisories and compatibility.
- When an advisory on shipped code is suppressed and not fixed, record the advisory, the package and version, the reason the code is not reachable, and an expiry.

## Report

- Package, exact version, registry, licence, what was checked, what was not, and whether install scripts ran.

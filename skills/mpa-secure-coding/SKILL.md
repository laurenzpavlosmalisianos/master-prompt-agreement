---
name: mpa-secure-coding
description: "Checks for app code that handles authentication, authorization, untrusted input, or secrets. Use when changing login, OIDC/JWT, access checks, one-time links, CORS/CSRF, rate limits, HTTP, GraphQL, gRPC, or webhook endpoints, or command strings built from data."
---

# Secure coding

Name the trust boundaries the change touches (input source, privilege, reachable targets) and review the finished diff as an attacker would.

## Input and interpretation

- For files and embedded databases, open through handle-relative APIs and authorize the opened handle. Checking a path and then reopening it leaves a race; where a path check precedes the open (including new files whose existing parent directory is resolved), canonicalize and verify containment with a trailing path separator or exact-match boundary so sibling prefixes do not match, and fail closed if canonicalization fails rather than falling back to an unresolved or symlinked path.
- Reject CR and LF individually in single-line commands and header fields, including names, keywords, and greetings. Some HTTP/1 recipients accept a bare LF as a line break. Injected response headers can change cookies, caching, or browser security policy without running script. Use protocol framing for multiline data and escape record delimiters in logs.
- Reject NUL bytes in identifiers, file paths, and authentication inputs where downstream parsers, libraries, or databases truncate or compare them differently.
- Treat untrusted schema or stylesheet processors, documentation generators, and external ML model packages as code execution. Disable script or extension execution, automatic source compilation, bundled class or bytecode loading, and unsafe deserialization fallbacks; pin immutable revisions or digests, and validate and load the same local bytes so remote files cannot be swapped between scan and load.
- Apply security checks to the same parsed values the handler uses. Compare HTTP field names and media type and subtype tokens case-insensitively, preserve case-sensitive parameter values, and reject ambiguous input that the checking and handling layers interpret differently.
- Every nested parser reads a command string again: `ssh host cmd`, `sudo sh -c`, `su -c`, cron lines, Makefile recipes, CI fields. Pass data as arguments, standard input, files, or environment variables instead of interpolating it into command strings.

## Authorization

- Do not authorize sensitive actions from an inbound sender address or passing SPF, DKIM, DMARC, or ARC results alone. Confirm the request through an independently authenticated channel already bound to the account.
- An OIDC ID token is not an API bearer token, and an access token is not proof of user identity. Validate signature, issuer, audience, and expiry, plus `nonce` on ID tokens.
- Bind multi-step authentication and external identity-broker session state to the specific authenticated principal so completion by one identity cannot authenticate another session or account.
- Where a one-time link carries a reset, login, or invite token, serve its landing page with `Referrer-Policy: no-referrer` and no third-party scripts, and redirect to a URL without the token once it is read.
- A validation layer that returns success without an authorization check is a bypass. Authorization runs first and fails closed, including when the check throws, times out, lacks configuration, or has nothing to check: `all()` over an empty list of rules is true.
- Enforce authorization inside the service itself rather than trusting upstream gateway or proxy headers alone. Trust forwarding headers only from configured proxies, and have the first trusted proxy strip client-supplied forwarding headers. Use a fixed hop count only when every ingress path shares that topology, and check that external requests cannot acquire internal privileges.

## Requests, responses, and secrets

- Set limits before exposing an expensive operation (page size, payload, query complexity or depth, rate, concurrency, paid-API spend per principal) and rate-limit login, password reset, and second-factor endpoints.
- Do not reflect an unvalidated `Origin` header (or a loose suffix or regex match) in CORS responses with credentials. Keep CSRF protection on every state-changing route that browsers authenticate automatically; exempt only webhooks that verify a signature.
- Authorize the resource and operation before signing a proxy request. Build signed parameters from an explicit allowlist and reject unauthorized response-header overrides. Include permitted response variations in the shared cache key or disable shared caching for them.
- Bind an explicit purpose or context to every HMAC and signature, and keep signing keys separate across unrelated features, so attacker-influenced data signed by one endpoint cannot be replayed as trusted metadata or types in another.
- Validate server-side request destinations, including webhook URLs, OAuth and OpenID discovery URLs, and every endpoint obtained from metadata. Restrict schemes, hosts, and ports. Block loopback, private, link-local, reserved, and metadata destinations over IPv4 and IPv6 unless an internal destination is explicitly authorized.
- Enforce the address check at connection time, using an approved address or an egress proxy that applies the policy. Preserve the hostname for TLS verification and SNI. Disable redirects or validate each hop again and prevent credentials from crossing origins.
- Bind development and local tool servers to loopback by default, and keep strict `Host` and `Origin` allowlists and authentication enabled on loopback as well because loopback binding alone does not stop browser DNS rebinding; where remote access is needed, restrict who can connect too.
- Authenticate update metadata against a trusted root independent of the download server, verify every installed payload (including scripts) against its authorized digest or signature, reject unauthorized rollback, expired metadata, and verification failures, and isolate signing authority from distribution.
- Secrets do not go in command arguments (visible in process lists), and `set -x` stays off around them.
- Keep credentials, reset tokens, and session identifiers out of error responses and audit or build logs readable by lower-privileged or external users.

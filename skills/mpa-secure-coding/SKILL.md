---
name: mpa-secure-coding
description: "Checks for app code that handles authentication, authorization, untrusted input, or secrets. Use when changing login, OIDC/JWT, access checks, one-time links, CORS/CSRF, rate limits, HTTP, GraphQL, gRPC, or webhook endpoints, or command strings built from data."
---

# Secure coding

Name the trust boundaries the change touches (input source, privilege, reachable targets) and review the finished diff as an attacker would.

## Input and interpretation

- For files and embedded databases, resolve access beneath a trusted directory and enforce containment during the open, including symlinks and the final component of a new path; authorize before destructive operations. Where a preliminary path check is unavoidable, resolve the existing path or parent, compare whole path components, and fail closed on resolution errors; keep using the validated handle.
- Reject CR and LF individually in single-line commands and header fields, including names, keywords, and greetings. Some HTTP/1 recipients accept a bare LF as a line break. Injected response headers can change cookies, caching, or browser security policy without running script. Use protocol framing for multiline data and escape record delimiters in logs.
- For untrusted documents, schemas, and stylesheets, disable unnecessary external resource resolution, scripts, extensions, and automatic compilation; isolate processors that require those capabilities.
- Inspect model packages for executable loaders, bundled code, and unsafe deserialization. Pin an immutable revision or verified digest, load the same local artifacts that passed review (including auxiliary files), and do not fall back to an executable format on failure.
- Apply security checks to the same parsed values the handler uses. Compare HTTP field names and media type and subtype tokens case-insensitively, preserve case-sensitive parameter values, and reject ambiguous input that the checking and handling layers interpret differently. Reject embedded NULs where a downstream identifier, path, or authentication parser truncates or compares the value differently.
- Every nested parser reads a command string again: `ssh host cmd`, `sudo sh -c`, `su -c`, cron lines, Makefile recipes, CI fields. Pass data as arguments, standard input, files, or environment variables instead of interpolating it into command strings.
- Even when avoiding shell interpolation, passing untrusted filenames or values as command arguments still exposes whitespace splitting (`xargs` without NUL delimiters), leading-dash option injection, and tool-specific wildcard or pathspec expansion. Pass untrusted paths NUL-delimited, separate options with `--`, and disable literal-vs-glob ambiguity where the tool expands patterns after `--` (such as Git pathspecs with `--literal-pathspecs` or `:(literal)`).

## Authorization

- Do not authorize sensitive actions from an inbound sender address or passing SPF, DKIM, DMARC, or ARC results alone. Confirm the request through an independently authenticated channel already bound to the account.
- An OIDC ID token is not an API bearer token, and an access token is not proof of user identity. Validate signature, issuer, audience, and expiry, plus `nonce` on ID tokens.
- Bind each authentication transaction to its initiating session and intended operation; on completion, verify the expected issuer and authenticated subject before changing that session or linking an account, and reject reused, mismatched, and expired transaction state.
- Where a one-time link carries a reset, login, or invite token, serve its landing page with `Referrer-Policy: no-referrer` and no third-party scripts, and redirect to a URL without the token once it is read.
- A validation layer that returns success without an authorization check is a bypass. Authorization runs first and fails closed, including when the check throws, times out, lacks configuration, or has nothing to check: `all()` over an empty list of rules is true.
- Enforce authorization inside the service itself rather than trusting upstream gateway or proxy headers alone. Trust forwarding headers only from configured proxies, and have the first trusted proxy strip client-supplied forwarding headers. Use a fixed hop count only when every ingress path shares that topology, and check that external requests cannot acquire internal privileges.

## Requests, responses, and secrets

- Set limits before exposing an expensive operation (page size, payload, query complexity or depth, rate, concurrency, paid-API spend per principal) and rate-limit login, password reset, and second-factor endpoints.
- Do not reflect an unvalidated `Origin` header (or a loose suffix or regex match) in CORS responses with credentials. Keep CSRF protection on every state-changing route that browsers authenticate automatically; exempt only webhooks that verify a signature.
- Authorize the resource and operation before signing a proxy request. Build signed parameters from an explicit allowlist and reject unauthorized response-header overrides. Include permitted response variations in the shared cache key or disable shared caching for them.
- For application-defined signed or MAC-protected data, authenticate an unambiguous message type and purpose and verify both before use. Separate keys across unrelated trust domains, and preserve the exact encoding and verification rules of established protocols.
- Validate server-side request destinations, including webhook URLs, OAuth and OpenID discovery URLs, and every endpoint obtained from metadata. Restrict schemes, hosts, and ports. Block loopback, private, link-local, reserved, and metadata destinations over IPv4 and IPv6 unless an internal destination is explicitly authorized.
- Enforce the address check at connection time, using an approved address or an egress proxy that applies the policy. Preserve the hostname for TLS verification and SNI. Disable redirects or validate each hop again and prevent credentials from crossing origins.
- Bind development and local tool HTTP servers to loopback by default. Allow only expected hostnames and browser origins, including on loopback, authenticate access to sensitive data and privileged operations independently of those headers, and restrict remote connectivity explicitly when needed.
- Authenticate update metadata against a trusted root independent of the download server, verify every installed payload (including scripts) against its authorized digest or signature, reject unauthorized rollback, expired metadata, and verification failures, and isolate signing authority from distribution.
- Secrets do not go in command arguments (visible in process lists), and `set -x` stays off around them. Keep passwords, reset tokens, session identifiers, and other credentials out of error responses and logs; use a separate correlation identifier when events must be linked.
- Store integration credentials in dedicated secret or connection stores rather than plain workflow fields, configuration scripts, or URLs, where values replicate into analytics, history, and logs and survive pausing or deleting the workflow. Prefer short-lived federated workload credentials over supplying long-lived static client secrets to external services.

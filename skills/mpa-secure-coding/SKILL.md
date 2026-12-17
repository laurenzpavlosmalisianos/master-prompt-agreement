---
name: mpa-secure-coding
description: "Checks for app code that handles authentication, authorization, untrusted input, or secrets. Use when changing login, OIDC/JWT, access checks, one-time links, CORS/CSRF, rate limits, HTTP, GraphQL, gRPC, or webhook endpoints, or command strings built from data."
---

# Secure coding

Name the trust boundaries the change touches (input source, privilege, reachable targets) and review the finished diff as an attacker would.

## Input and interpretation

- For files and embedded databases, open through handle-relative APIs and authorize the opened handle. Checking a path and then reopening it leaves a race.
- Reject CR and LF in single-line command and header fields (SMTP, HTTP headers, IMAP), including names, keywords, and greetings. Use protocol framing for multiline data and escape record delimiters in logs.
- Every nested parser reads a command string again: `ssh host cmd`, `sudo sh -c`, `su -c`, cron lines, Makefile recipes, CI fields. Pass data as arguments, standard input, files, or environment variables instead of interpolating it into command strings.

## Authorization

- A passing SPF, DKIM, DMARC, or ARC result says which servers handled a message, not which person sent it, and a shared mail provider can pass for every domain that authorizes it. Do not let the sender of an inbound message authorize an action; confirm through a channel the application controls.
- An OIDC ID token is not an API bearer token, and an access token is not proof of user identity. Validate signature, issuer, audience, and expiry, plus `nonce` on ID tokens.
- Where a one-time link carries a reset, login, or invite token, serve its landing page with `Referrer-Policy: no-referrer` and no third-party scripts, and redirect to a URL without the token once it is read.
- A validation layer that returns success without an authorization check is a bypass. Authorization runs first and fails closed, including when the check throws, times out, lacks configuration, or has nothing to check: `all()` over an empty list of rules is true.
- Enforce authorization inside the service itself rather than trusting upstream gateway or proxy headers alone. Trust forwarding headers only from configured proxies, and have the first trusted proxy strip client-supplied forwarding headers. Use a fixed hop count only when every ingress path shares that topology, and check that external requests cannot acquire internal privileges.

## Requests, responses, and secrets

- Set limits before exposing an expensive operation (page size, payload, query complexity or depth, rate, concurrency, paid-API spend per principal) and rate-limit login, password reset, and second-factor endpoints.
- Do not reflect an unvalidated `Origin` header (or a loose suffix or regex match) in CORS responses with credentials. Keep CSRF protection on every state-changing route that browsers authenticate automatically; exempt only webhooks that verify a signature.
- Authorize the resource and operation before signing a proxy request. Build signed parameters from an explicit allowlist and reject unauthorized response-header overrides. Include permitted response variations in the shared cache key or disable shared caching for them.
- Bind development servers to loopback by default; where remote access is needed, restrict who can connect and keep host and origin checks enabled.
- An updater verifies a signature on every file it downloads, scripts included, against a key that the update server does not hold, and installs nothing that fails. Otherwise whoever controls the update host runs code on every install.
- Secrets do not go in command arguments (visible in process lists), and `set -x` stays off around them.

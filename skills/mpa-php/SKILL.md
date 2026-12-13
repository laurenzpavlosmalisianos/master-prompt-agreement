---
name: mpa-php
description: "PHP and Laravel release changes through PHP 8.6 and Laravel 13 and checks that are easy to miss. Use for any work on PHP code: sessions, serialization, file paths, Composer, Eloquent, or a PHP or framework upgrade."
---

# PHP and Laravel

Current to PHP 8.6.0 and Laravel 13.46.0. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://www.php.net/ChangeLog-8.php, https://laravel.com/php/docs/releases) before relying on this file.

## PHP

- Do not pass untrusted input to `unserialize()`, even with `allowed_classes => false`; parser bugs stay reachable. Use `json_decode` with `JSON_THROW_ON_ERROR` and a depth limit.
- Reject stream wrappers (`phar://`, `php://filter`, `data://`, `expect://`) in user-influenced paths, and never call `Phar::getMetadata()` or `PharFileInfo::getMetadata()` on untrusted archives because both unserialize archive metadata.
- When validating paths with `realpath()`, check containment against `rtrim($base, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR` (or exact equality when `$base` itself is valid) to prevent `/base_evil` prefix matches, and resolve the existing parent directory when creating new files (`realpath()` returns `false` on missing paths). `open_basedir` is a backstop; note the residual check-then-open race where PHP lacks handle-relative opens.
- Long-lived workers (FrankenPHP, RoadRunner, Swoole, Octane) keep statics and singletons alive between requests; reset request state and recycle workers after a bounded request count.
- PHP 8.6 turns on `session.use_strict_mode` and `session.cookie_httponly` and sets `session.cookie_samesite` to `Lax` by default; on upgrade, test flows that need the session cookie on a cross-site POST (payment or SSO returns) and custom session handlers that accept unknown IDs.
- PHP 8.6: `file_exists()`, `is_file()`, `stat()` and the other file-status functions, `getenv()`, and `parse_str()` throw `ValueError` when the argument holds a NUL byte. `trim()`, `ltrim()`, and `rtrim()` also strip form feed by default, and `preg_grep()` returns false on a PCRE error instead of a partial array.
- PHP 8.6 adds `sodium_crypto_kem_*` (X-Wing: ML-KEM-768 with X25519) and `sodium_crypto_kem_mlkem768_*` where it is built against libsodium 1.0.22 or newer, so check `function_exists()` first. TLS in streams follows the OpenSSL that PHP links (`OPENSSL_VERSION_TEXT`), and cURL the library in `curl_version()['ssl_version']`; the post-quantum hybrid `X25519MLKEM768` needs OpenSSL 3.5 or newer.
- Require 8.6.0, 8.5.13, 8.4.28, 8.3.37, or 8.2.36, or a newer release of the same line; 8.2 is at the end of its security support, so plan the move off it. These releases fix remote code execution through partially overwritten session files and through a session serializer mismatch (CVE-2026-126714, CVE-2026-115560), PHP-FPM request smuggling through an unread request body (CVE-2026-129289), a PHAR signature bypass (CVE-2026-128090), and `HTTPS` or `FTPS` URL schemes in mixed case sent in plaintext (CVE-2026-128064).
- Run `composer audit` for known advisories alongside the project's static analysis (`phpstan` or `psalm`) and tests.

## Laravel

- The name Laravel also covers Laravel for Rust and Laravel for Go, separate frameworks in beta, and a `laravel` command (in `~/.laravel/bin`; `laravel --version` starts with `Laravel CLI`) whose `laravel new` asks for the language. The Composer installer and other tools provide a command of the same name, and the first on `PATH` wins. A project with `Cargo.toml` or `go.mod` and no `composer.json` is not the PHP framework: this section does not apply, and `mpa-rust` and `mpa-go` have the entries for those frameworks.
- 13.46.0: `TrustProxies` drops an `X-Forwarded-Prefix` that is not a plain path, such as one holding `//`, a backslash, `?`, `#`, or whitespace, and adds a missing leading slash. Before, a prefix from a trusted proxy could change the host in URLs built by `url()`, `route()`, and `asset()`. `enforceSameOrigin()` on a redirect builds `Location` from the request's own host, which closes an open redirect through URLs that parsers read differently. Upgrade.
- 13.45.0 makes `TrustProxies` with `*` trust only the address that connects (`REMOTE_ADDR`) again. From 13.20.0 to 13.44.1 `*` trusted every address, so the leftmost `X-Forwarded-For` value, which the client writes, became the request IP in rate limits, allowlists, and logs. Upgrade; behind more than one proxy, list their addresses or ranges, because `*` no longer reaches past the nearest one.
- 13.45.0: the `dimensions` rule fails an SVG upload unless the same field allows SVG through `image:allow_svg`, `mimes:svg`, or `mimetypes:image/svg+xml`. Before, any SVG passed `dimensions` unmeasured, so a field guarded only by that rule accepted script-bearing SVG files.
- Laravel 13.44.0 is the first release that supports PHP 8.6: it fixes collection sorting and validation trimming for 8.6 and tests on it. The support table in the documentation still lists PHP 8.3 to 8.5. Raise Laravel to 13.44.0 or newer before raising PHP to 8.6.
- Avoid `$guarded = []` (or `#[Guarded([])]` and `#[Unguarded]`, Laravel 13+), `Model::unguard()`, `forceFill()`, and passing `$request->all()` into `create`/`update`/`fill`; declare `$fillable` (or `#[Fillable]`, 13+) and pass `$request->validated()`.
- Keep the cache `serializable_classes` allowlist explicit (`false` in the Laravel 13 skeleton) and session serialization at `json`; with a leaked `APP_KEY`, PHP-serialized cache or session data is an unserialize gadget path. Switching sessions from `php` to `json` logs users out.

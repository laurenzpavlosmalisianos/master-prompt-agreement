---
name: mpa-python
description: "Python release changes through 3.15 and checks that are easy to miss. Use for any work on Python code or packaging: archive extraction, text encodings, threads, URLs built from untrusted input, or a Python version upgrade."
---

# Python

Current to Python 3.15.3. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than 3.15.3, read the release notes (https://docs.python.org/3/whatsnew/) before relying on this file.

- Archives: validate member paths, link targets, member counts, and total uncompressed sizes against the extraction root before extracting. Pass `filter="data"` to `tarfile` extraction where supported (test `hasattr(tarfile, "data_filter")`, not the version number; default from 3.14) alongside path and size checks, because filters do not stop decompression bombs and unpatched builds have had filter bypasses. `zipfile` has no `filter` parameter and `zipfile.Path` does not sanitize.
- `urljoin(base, untrusted)` can replace the host.
- Do not rely on the global interpreter lock for thread safety; free-threaded builds run without it.
- 3.15 reads and writes text as UTF-8 when no `encoding` is given, whatever the locale (PEP 686). Pass `encoding` in code that runs on several versions; `encoding="locale"` keeps the old behaviour for one call, and `PYTHONUTF8=0` for a process. `base64.urlsafe_b64decode()` accepts unpadded input unless `padded=True` is passed.
- 3.15 adds `SSLContext.set_groups()`, which takes several TLS key-exchange groups, post-quantum ones included, where `set_ecdh_curve()` takes one curve; `SSLSocket.group()` (OpenSSL 3.2+) names the group a connection uses, and `SSLContext.get_groups()` (OpenSSL 3.5+) lists what is available. Whether the hybrid `X25519MLKEM768` is offered depends on the OpenSSL that Python runs with (`ssl.OPENSSL_VERSION`, 3.5 or newer), not on the Python version, and a context that sets one curve excludes it.
- 3.15 and 3.14 get bug fixes; 3.13, 3.12, and 3.11 get security fixes only, and 3.10 and older get none.
- Require 3.15.3 or 3.14.11, or a newer release of the same line; on 3.13, require 3.13.18. 3.15.3 and 3.14.11 fix security flaws across the standard library and bundled libraries; 3.13.18 is the newest 3.13 release and lacks these fixes. In 3.15.3 and 3.14.11, the `tar` and `data` extraction filters refuse a member name or link target with a drive that is not absolute, such as `C:foo` (CVE-2026-107784); on Windows `os.path.realpath()` resolves a broken relative link reached through a directory link correctly, which a filtered extraction relied on; `ProxyBasicAuthHandler` and `ProxyDigestAuthHandler` no longer answer a 407 from a server that is not a proxy; `http.cookies` raises `CookieError` when the value set for an attribute other than `comment` contains `;`; and the command-line interfaces of `gzip`, `tarfile`, and `zipfile` no longer import modules from the directory they extract into (CVE-2026-115791).
- 3.15.2, 3.14.10, and 3.13.18 make the `tar` extraction filter reject a link member that resolves to the destination directory itself (CVE-2026-114583), and 3.15.2 fixes a deadlock in 3.15.0 and 3.15.1 when threads import `package.submodule` for the first time at once.

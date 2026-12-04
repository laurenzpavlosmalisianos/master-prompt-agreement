---
name: mpa-python
description: "Python release changes through 3.15 and checks that are easy to miss. Use for any work on Python code or packaging: archive extraction, text encodings, threads, URLs built from untrusted input, or a Python version upgrade."
---

# Python

Current to Python 3.15.2. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than 3.15.2, read the release notes (https://docs.python.org/3/whatsnew/) before relying on this file.

- Archives: validate member paths, link targets, member counts, and total uncompressed sizes against the extraction root before extracting. Pass `filter="data"` to `tarfile` extraction where supported (test `hasattr(tarfile, "data_filter")`, not the version number; default from 3.14) alongside path and size checks, because filters do not stop decompression bombs and unpatched builds have had filter bypasses. `zipfile` has no `filter` parameter and `zipfile.Path` does not sanitize.
- `urljoin(base, untrusted)` can replace the host.
- Do not rely on the global interpreter lock for thread safety; free-threaded builds run without it.
- 3.15 reads and writes text as UTF-8 when no `encoding` is given, whatever the locale (PEP 686). Pass `encoding` in code that runs on several versions; `encoding="locale"` keeps the old behaviour for one call, and `PYTHONUTF8=0` for a process. `base64.urlsafe_b64decode()` accepts unpadded input unless `padded=True` is passed.
- 3.15 adds `SSLContext.set_groups()`, which takes several TLS key-exchange groups, post-quantum ones included, where `set_ecdh_curve()` takes one curve; `SSLSocket.group()` (OpenSSL 3.2+) names the group a connection uses, and `SSLContext.get_groups()` (OpenSSL 3.5+) lists what is available. Whether the hybrid `X25519MLKEM768` is offered depends on the OpenSSL that Python runs with (`ssl.OPENSSL_VERSION`, 3.5 or newer), not on the Python version, and a context that sets one curve excludes it.
- 3.15 and 3.14 get bug fixes; 3.13, 3.12, and 3.11 get security fixes only, and 3.10 and older get none.
- Require 3.15.2, 3.14.10, or 3.13.18, or a newer release of the same line: from these the `tar` extraction filter rejects a link member that resolves to the destination directory itself (CVE-2026-114583). 3.15.2 also fixes a deadlock in 3.15.0 and 3.15.1 when threads import `package.submodule` for the first time at once.

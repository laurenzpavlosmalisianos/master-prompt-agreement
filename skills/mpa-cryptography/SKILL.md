---
name: mpa-cryptography
description: "Post-quantum and TLS changes through OpenSSL 4.1 and OpenSSH 10.7 and checks that are easy to miss. Use when planning a post-quantum migration, choosing or configuring algorithms, key sizes, TLS versions or groups, certificates and chains, SSH key exchange, or signatures, or upgrading a cryptographic library."
---

# Cryptography

Current to FIPS 203, 204, and 205, OpenSSL 4.1.1, OpenSSH 10.7 (portable 10.7p1 and 10.7p2), and Chrome Root Program Policy 1.8. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://csrc.nist.gov/projects/post-quantum-cryptography, https://openssl-library.org/news/timeline/, https://www.openssh.org/releasenotes.html, https://googlechrome.github.io/chromerootprogram/, https://blog.google/security/rss/) before relying on this file.

## What to use

- Key exchange: a post-quantum hybrid, `X25519MLKEM768` in TLS 1.3 and `mlkem768x25519-sha256` in SSH. Traffic recorded today can be decrypted once a quantum computer breaks its key exchange, so key exchange moves first.
- Signatures that have to resist a quantum computer: ML-DSA, or the hash-based SLH-DSA. Public authorities issue no post-quantum certificates yet (the planned form is Merkle Tree Certificates): do not wait for them.
- Take the algorithms from the runtime or its cryptographic library (OpenSSL 3.5 or newer), not from a hand-written or unreviewed package. Falcon and HQC are not final standards.
- Symmetric ciphers and hashes with at least 128 bits of security need no replacement; CNSA asks for AES-256 and SHA-384 or SHA-512.
- Store an algorithm identifier with every key, ciphertext, and signature, and read the choice from configuration, so that the next change is not a format migration.

## Migration order

The NSA's advisory on moving to post-quantum cryptography puts six actions in this order, widest reach first. Keep the order.

1. Inventory where cryptography runs: TLS, IPsec, SSH, certificates, code signing, Wi-Fi, and identity credentials, on internet-facing and internal systems. Record the algorithms, the product with its patch level, and the owner. Flag what CNSA does not approve (DSA, EdDSA, curves other than P-384 and P-521, deprecated Diffie-Hellman groups, pairing-based schemes), and put first what is internet-facing, widely depended on, critical, or guards long-lived secrets.
2. Move every TLS server and load balancer to TLS 1.3 with post-quantum settings on (a hybrid as in RFC 10024) or, where the product has none, the strongest approved classical ones; remove weaker curves and deprecated Diffie-Hellman groups, then validate and document. Where 1.3 is not possible, use TLS 1.2 with CNSA 1.0, and record what can do neither.
3. Set up certificate authorities and roots of trust that handle post-quantum algorithms, or ask the provider for them; a root has RSA 3072 or P-384 as its base size.
4. Review certificates, chains, and credentials: reissue those on deprecated algorithms, sign software, firmware, and update packages again, install the vendor updates that verify the new signatures, remove old chains and trust anchors from configuration, and record who owns each certificate and signing process.
5. Install the software and firmware updates that enable post-quantum algorithms, tested first, widest deployed first; ask the vendor where none exists. Then set each product to the approved profile only: no other default stays.
6. For what cannot be upgraded, write a mitigation plan (CNSA 1.0 in the meantime), isolate the system, and detect weak cryptography in live traffic; the findings drive the next fixes and show whether a change worked.

What a step cannot fix goes into the mitigation plan of step 6.

CNSA 2.0 (national security systems): ML-KEM-1024, ML-DSA-87, AES-256, SHA-384 or SHA-512, and LMS or XMSS for firmware and software signing. CNSA 1.0, the classical fallback: P-384, RSA and Diffie-Hellman from 3072 bits, AES-256, SHA-384.

## Key exchange

- TLS: `X25519MLKEM768` runs ML-KEM-768 beside X25519; `SecP384r1MLKEM1024` pairs the CNSA parameters. Hybrids exist in TLS 1.3 only, where the group list, not the cipher string, chooses the key exchange. A cap at TLS 1.2, or a list of groups or curves written before the hybrid existed, removes it without an error: leave the list to the library, or put the hybrid first and keep classical groups after it for older peers.
- The `X25519MLKEM768` client share is 1,216 bytes, so the first handshake message usually spans two packets. A handshake that times out through one firewall, proxy, or load balancer points at a device that mishandles the split: update it and keep the hybrid.
- OpenSSL 3.5.0 is the first release with ML-KEM, ML-DSA, and SLH-DSA, and its default groups put the hybrid first; 3.0 to 3.4 have none built in. `openssl list -tls1_3 -tls-groups` (3.5+) shows what a build offers, and `openssl s_client -groups X25519MLKEM768 -connect example.com:443` fails against a server that does not accept the hybrid.
- Require OpenSSL 4.1.1, 4.0.4, or 3.5.10 (long-term support), which hold the current security fixes. Every other series, 3.6 and 3.0 included, is out of support upstream; a distribution may still patch its own package.
- OpenSSH: require 10.7 (portable `10.7p1` and `10.7p2` ship identical tarballs because `10.7p1` reports itself as `10.7p2`) for the `-O proxy` client use-after-free, Kerberos ticket substitution, RSA/SHA-1 `SSH_BUG_SIGTYPE` bypass, and portable non-NULL password salt enforcement in `sys_auth_passwd()` (following 10.6p2's musl fix). In 10.7, `ssh-keygen` defaults to ECDSA P-384 instead of `ed25519`; `ssh-mldsa87-p384` (and `-cert`) and `sk-ecdsa-sha2-nistp384` (with the `@openssh.com` suffix) are added; default public-key signature preference puts post-quantum hybrids (`ssh-mldsa44-ed25519`, `ssh-mldsa87-p384`) first; and default non-PQ key exchange prefers `ecdh-sha2-nistp384` and `ecdh-sha2-nistp521` ahead of `curve25519-sha256` and `ecdh-sha2-nistp256`. `mlkem768x25519-sha256` is the default key exchange from 10.0 and exists from 9.9; 9.0 to 9.9 prefer the older hybrid `sntrup761x25519-sha512`, named with the suffix `@openssh.com` before 9.9. From 10.1 the client warns, and from 10.6 the server logs, when a connection settles on a key exchange that is not post-quantum (`WarnWeakCrypto`, on by default). The cause is an old peer or a `KexAlgorithms` line that pins classical methods: remove the pin and do not silence the warning. 10.6 enables the hybrid signature key type `ssh-mldsa44-ed25519` without the `@openssh.com` suffix of the experimental one, whose keys are generated again. Portable 10.6p2 works around a password authentication bypass in `sshd` on Linux with musl libc and PAM off.
- OpenSSH 10.7 breaking and hardening changes: `RequiredRSASize` applies to certificate CA keys as well as leaf keys; an algorithm allowlist that excludes every default (such as `-*`) now errors instead of falling back to defaults; portable LDNS (`VerifyHostKeyDNS`) is downgraded to `--with-experimental-ldns`; `%C` and `%j` `ControlPath` hashes changed so older multiplexing sockets no longer match; `sftp-server` on Linux refuses `procfs` by default (`-O allow-procfs`); forwarded `ssh-agent` blocks remote FIDO key additions and PKCS#11 provider removals by default (`-O allow-remote-fido`, `-O allow-remote-pkcs11`); and `ssh-keyscan -O json` emits negotiated algorithms and host-key metadata for cryptographic inventory.

## Certificates and signatures

- A chain for a public site holds no certification authority key on ECDSA P-256: Chrome and Microsoft Edge (including WebView2) are withdrawing trust from publicly trusted CA keys on P-256 (locally trusted private PKIs are separate), and a chain that holds one ends in a full-page warning. Check the public key (not the signature algorithm) of every certificate on the path, the root included, which the server does not send: `openssl s_client -showcerts -connect example.com:443` prints the chain, and `openssl x509 -noout -text` shows `NIST CURVE: P-256` for such a key. The fix is another issuing chain from the authority or the hosting provider, ideally one that meets CNSA 1.0, not a new key on the server; both also ask operators to move the server's own key off P-256.
- Do not use a certificate from a public authority as a client certificate: Chrome Root Program Policy 1.8 limits what the authorities in Chrome's root store issue to server authentication, so a peer that requires client authentication rejects it. Client certificates come from a private authority.
- LMS and XMSS are stateful: each one-time key signs once, so a signing key restored from a backup or copied to a second machine breaks the scheme.

## Application code

- ML-KEM does not drop in for Diffie-Hellman: one side encapsulates to the other side's key, so a protocol that derives a secret from two long-term keys needs a new design, not a new function call.
- The sizes break fixed fields. An ML-KEM-768 key is 1,184 bytes and its ciphertext 1,088; an ML-DSA-65 public key is 1,952 bytes and a signature 3,309, against 32 and 64 for X25519 and Ed25519. Check database columns, headers, cookies, tokens, QR codes, and packet budgets.

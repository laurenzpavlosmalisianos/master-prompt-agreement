---
name: mpa-cryptography
description: "Post-quantum and TLS changes through OpenSSL 4.1 and OpenSSH 10.7 and checks that are easy to miss. Use when planning a post-quantum migration, choosing or configuring algorithms, key sizes, TLS versions or groups, certificates and chains, SSH key exchange, or signatures, or upgrading a cryptographic library."
---

# Cryptography

Current to FIPS 203, 204, and 205, OpenSSL 4.1.1, OpenSSH 10.7 (portable 10.7p1 and 10.7p2), and Chrome Root Program Policy 1.8. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://csrc.nist.gov/projects/post-quantum-cryptography, https://csrc.nist.gov/projects/crypto-transitions/timelines, https://openssl-library.org/news/timeline/, https://www.openssh.org/releasenotes.html, https://googlechrome.github.io/chromerootprogram/, https://blog.google/security/rss/) before relying on this file.

## What to use

- Key exchange: a post-quantum hybrid, `X25519MLKEM768` in TLS 1.3 and `mlkem768x25519-sha256` in SSH. Traffic recorded today can be decrypted once a quantum computer breaks its key exchange, so key exchange moves first.
- Signatures that have to resist a quantum computer: ML-DSA, or the hash-based SLH-DSA. Public authorities issue no post-quantum certificates yet (the planned form is Merkle Tree Certificates): do not wait for them.
- Do not choose standalone elliptic curves smaller than 384 bits (such as P-256, Ed25519, and P-224) or binary curves for new keys, signatures, or key establishment: NIST's revised transition guidelines (superseding SP 800-131A and IR 8547) deprecate or disallow them now, and disallow DSA and finite-field Diffie-Hellman or MQV with FIPS 186-type parameters (such as IKE groups 22, 23, and 24). Where post-quantum cryptography is not yet available, use NIST-approved interim classical parameters (P-384, P-521, Ed448 for signatures, or RSA and safe-prime Diffie-Hellman from 2048 bits; CNSA 1.0 for national security systems). A classical scheme may still serve as one component of an approved post-quantum hybrid key exchange or dual signature.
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

Urgency and prioritization (ODNI, ONCD, NSA, CISA, and NIST joint guidance): mitigate DSA, deprecated Diffie-Hellman groups (such as IKE groups 22, 23, and 24), and elliptic-curve pairing-based cryptography immediately by updating or reconfiguring to approved cryptography, applying compensating controls that eliminate adversary exposure, or adding protective layers until upgraded. Accelerate migration off prime-field elliptic curves other than P-384 or P-521 (such as ECDH P-256, ECDSA P-256, and Ed25519) to NIST post-quantum standards, or to approved interim algorithms where post-quantum implementations are not yet possible. Prioritize high-value assets and related systems when algorithm risk and exposure match, accounting for algorithm brittleness, long-term data confidentiality, keys underpinning trust infrastructure and authentication, exposure (internet-facing versus internal), and time to transition.

CNSA 2.0 (national security systems): ML-KEM-1024, ML-DSA-87, AES-256, SHA-384 or SHA-512, and LMS or XMSS for firmware and software signing. CNSA 1.0, the classical fallback: P-384, RSA and Diffie-Hellman from 3072 bits, AES-256, SHA-384.

## Key exchange

- TLS: `X25519MLKEM768` runs ML-KEM-768 beside X25519; `SecP384r1MLKEM1024` pairs the CNSA parameters. Hybrids exist in TLS 1.3 only, where the group list, not the cipher string, chooses the key exchange. A cap at TLS 1.2, or a list of groups or curves written before the hybrid existed, removes it without an error: leave the list to the library, or put the hybrid first and keep classical groups after it for older peers.
- The `X25519MLKEM768` client share is 1,216 bytes, so the first handshake message usually spans two packets. A handshake that times out through one firewall, proxy, or load balancer points at a device that mishandles the split: update it and keep the hybrid.
- OpenSSL 3.5.0 is the first release with ML-KEM, ML-DSA, and SLH-DSA, and its default groups put the hybrid first; 3.0 to 3.4 have none built in. `openssl list -tls1_3 -tls-groups` (3.5+) shows what a build offers, and `openssl s_client -groups X25519MLKEM768 -connect example.com:443` fails against a server that does not accept the hybrid.
- Require OpenSSL 4.1.1, 4.0.4, or 3.5.10 (long-term support), which hold the current security fixes. Every other series, 3.6 and 3.0 included, is out of support upstream; a distribution may still patch its own package.

## OpenSSH

- Require OpenSSH 10.7 or a vendor build with the equivalent security fixes. Portable 10.7p1 and 10.7p2 contain the same code and report 10.7p2. Priority fixes cover client multiplexing with `-O proxy`, Kerberos ticket substitution, and host impersonation through misconfigured LDNS with `VerifyHostKeyDNS`. Portable LDNS support requires `--with-experimental-ldns`; review deployments that rely on it.
- In 10.7, MIT Kerberos `KerberosAuthentication` requires a host keytab that verifies the KDC; check the server principal before upgrading. The server also closes the legacy `SSH_BUG_SIGTYPE` exception to RSA/SHA-1 restrictions.
- In 10.7, `ssh-keygen` defaults to ECDSA P-384. Public-key signature preferences favour hybrid signatures, including the new `ssh-mldsa87-p384` (and `-cert`). FIDO keys gain `sk-ecdsa-sha2-nistp384` (with the `@openssh.com` suffix). Among classical key exchanges, P-384 and P-521 move ahead of Curve25519 and P-256. Check explicit algorithm lists and key-generation scripts.
- In 10.7, `RequiredRSASize` also covers certificate CA keys, removing every default algorithm with a list such as `-*` fails configuration, a failing `KnownHostsCommand` is fatal, and changes to `%C` and `%j` can prevent reuse of older `ControlPath` sockets.
- In 10.7, `PermitListen` takes precedence over `GatewayPorts=yes`, forced `internal-sftp` sessions skip user and system SSH rc files and `xauth`, Linux `sftp-server` refuses `procfs` by default (`-O allow-procfs`), and forwarded agents refuse remote FIDO key additions and PKCS#11 provider removals by default (`-O allow-remote-fido`, `-O allow-remote-pkcs11`). `ssh-keyscan -O json` emits advertised and negotiated algorithms and presented host keys for inventory; authenticate collected keys independently.
- `mlkem768x25519-sha256` is the default key exchange from 10.0 and exists from 9.9; 9.0 to 9.9 prefer the older hybrid `sntrup761x25519-sha512`, named with the suffix `@openssh.com` before 9.9. From 10.1 the client warns, and from 10.6 the server logs, when a connection settles on a key exchange that is not post-quantum (`WarnWeakCrypto`, on by default). The cause is an old peer or a `KexAlgorithms` line that pins classical methods: remove the pin and do not silence the warning. 10.6 enables the hybrid signature key type `ssh-mldsa44-ed25519` without the `@openssh.com` suffix of the experimental one, whose keys are generated again.

## Certificates and signatures

- For public HTTPS, obtain a certificate path for Chrome and Microsoft Edge, including WebView2, with no ECDSA P-256 CA key. Inspect the public key (not the signature algorithm) of each intermediate and root in the path the client builds; `openssl s_client -showcerts` lists only certificates sent by the server. Check alternate paths and dependent origins too, and ask the CA or host for a replacement chain where needed, ideally one that meets CNSA 1.0. Moving the server's own key off P-256 is a separate recommendation; locally trusted private PKIs have separate trust rules.
- Do not use a certificate from a public authority as a client certificate: Chrome Root Program Policy 1.8 limits what the authorities in Chrome's root store issue to server authentication, so a peer that requires client authentication rejects it. Client certificates come from a private authority.
- LMS and XMSS are stateful: each one-time key signs once, so a signing key restored from a backup or copied to a second machine breaks the scheme.

## Application code

- ML-KEM does not drop in for Diffie-Hellman: one side encapsulates to the other side's key, so a protocol that derives a secret from two long-term keys needs a new design, not a new function call.
- The sizes break fixed fields. An ML-KEM-768 key is 1,184 bytes and its ciphertext 1,088; an ML-DSA-65 public key is 1,952 bytes and a signature 3,309, against 32 and 64 for X25519 and Ed25519. Check database columns, headers, cookies, tokens, QR codes, and packet budgets.

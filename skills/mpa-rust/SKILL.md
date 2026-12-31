---
name: mpa-rust
description: "Rust and Cargo release changes through Rust 1.101 and checks that are easy to miss. Use for any work on Rust code or Cargo manifests: dependencies and features, editions, unsafe or FFI code, tests that touch the environment, or a toolchain upgrade."
---

# Rust

Current to Rust 1.101.0 and Cargo 1.101. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://doc.rust-lang.org/stable/releases.html, https://doc.rust-lang.org/cargo/CHANGELOG.html) before relying on this file.

## Cargo

- Features unify across the workspace graph. Read `cargo tree -e features`; one member disabling a feature does not turn it off. From Rust 1.99, an edition 2024 or later member's `default-features = false` on a `workspace = true` dependency overrides the workspace entry for that member only; unification still enables the defaults if another member requests them. On earlier editions, or before 1.99, the member's setting leaves the defaults on unless the workspace entry also sets `default-features = false` (Cargo warns; edition 2024 before 1.99 errors).
- From Cargo 1.101, Git dependencies and Git registry indexes use the `git` executable for network fetches when available. Check Git and SSH configuration on developer machines and CI runners; do not rely on Cargo's `http.proxy`, `http.cainfo`, or `net.ssh.known-hosts` to configure the external client. `net.git-fetch-with-cli = false` selects the built-in backend.
- Cargo 1.101 stabilizes `profile.<name>.trim-paths`, which defaults to `"none"`; use `"object"` for compiled artifacts or `"all"` to include diagnostics. Check distributed artifacts for remaining paths and exclude debugger `*.trim-paths.json` files that reveal local paths.
- Cargo 1.101 adds `build.profile` and `install.profile` for default build and installation profiles. A program launched by `cargo run` no longer inherits Cargo's build-script `OUT_DIR`; pass any required runtime path explicitly.
- Do not locate intermediate build artifacts by their path under the build directory: the layout is not a stable interface and changed in Cargo 1.100. Read artifact paths from Cargo's JSON messages.
- From Cargo 1.100, `cargo install` builds with the `Cargo.lock` published in the package, and `--locked` no longer changes which versions it picks. `registry.global-min-publish-age` or `registries.<name>.min-publish-age` (for example `"7 days"`) makes the resolver skip versions published more recently, unless `Cargo.lock` already holds them.
- From Cargo 1.99, incremental compilation is off by default when the `CI` environment variable is set.

## Language

- Rust 1.101 rejects expression `#[cfg]` attributes whose removal leaves invalid syntax, even with a true predicate, and rejects ambiguous tool attributes and attribute macros. It also closes cases where a field or element assignment allowed replacement of the matched place during a guard or of a slice during nested indexing.
- 1.100 stabilizes the never type: `Infallible` is an alias of `!`, and the fallback for a diverging expression is `!` on every edition, which can change what is inferred. Closures capture variables used in `if let` more precisely, which can bring new errors, and `box` patterns no longer parse. In 1.100.0 some types are not seen as implementing `Iterator`; 1.100.1 fixes it.
- 1.99.0 miscompiles FFI functions that return `bool` on x86_64; 1.99.1 fixes it.

## Crates

- rustls 0.23 has the post-quantum hybrid key exchange `X25519MLKEM768` only in its default `aws-lc-rs` provider. A build that selects the `ring` provider keeps X25519 and the NIST curves and has no post-quantum key exchange, without an error.
- Laravel for Rust (also written Laravel Rust) is the `laravel-rust` crate, a beta that needs Rust 1.99: a release before 1.0 can break APIs and configuration. Do not write its API from memory of Laravel for PHP, of another Rust framework, or of an earlier release. Read the guides that the crate bundles for the locked version: the application's `writing-laravel-rust-apps` skill gives the command that prints their directory, and `documentation.md` there is the index. Upgrade in the order of the application's `upgrading-laravel-rust` skill: note the resolved version (`cargo pkgid laravel-rust`); raise the crate with `cargo update -p laravel-rust`, after changing the requirement in `Cargo.toml` and keeping its `features` where the step crosses a 0.x minor; read `docs/upgrade.md` of the new version in full; apply every section newer than the old version, oldest first; then run `cargo fmt`, `cargo clippy --all-targets`, `cargo test`, and `cargo run -- route:list`.

## Unsafe code

- In Rust 1.101, equal size and alignment alone do not establish ABI compatibility for zero-sized types; recheck `repr(C)` types and arrays at FFI boundaries. Even a zero-length array needs an element type with trivial ABI to qualify for trivial ABI.
- Prefer `OnceLock`, `LazyLock` (1.80), or atomics to `static mut`. Never call `env::set_var` or `remove_var` while other threads (including parallel tests) run, and do not silence Rust 2024's `unsafe` requirement with an unjustified `unsafe` block.
- Report a memory-safety bug as confirmed only with a safe caller that reaches it or an executable witness; otherwise label it a hypothesis.

## Operating system boundaries

- `unwrap`, unchecked indexing, and unchecked arithmetic on attacker-controlled input are denial-of-service bugs.

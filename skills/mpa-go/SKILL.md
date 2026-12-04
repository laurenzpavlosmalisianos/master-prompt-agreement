---
name: mpa-go
description: "Go release changes through 1.27 and checks that are easy to miss. Use for any work on Go code: go.mod and toolchain directives, goroutines, serialization, unsafe or cgo code, or a Go version upgrade."
---

# Go

Current to Go 1.27.4. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than 1.27.4, read the release notes (https://go.dev/doc/devel/release) before relying on this file.

- Raising the `go` directive changes language semantics and `GODEBUG` defaults for the module and raises the floor for consumers. Do it only when the task calls for it, and check the release notes for changed defaults and removed compatibility settings.
- Run `go test -race` on changed concurrent code; the race detector finds only races the tests execute.
- From 1.27 the `goroutineleak` profile in `runtime/pprof` finds goroutines that are blocked for good; it can miss one whose blocking channel or lock is still referenced from a global or a runnable goroutine.
- Changing a serializer's version or options can change wire bytes, duplicate-key handling, and error text while compiling cleanly; compare wire output. From 1.27 `encoding/json` runs on the v2 implementation, so a toolchain upgrade alone can change its error text.
- `crypto/tls` offers the post-quantum hybrid `X25519MLKEM768` by default from 1.24, and `SecP256r1MLKEM768` and `SecP384r1MLKEM1024` from 1.26, only while `Config.CurvePreferences` is nil: a list of classical curves written by hand turns them off without an error. `crypto/mlkem` (1.24) and `crypto/mldsa` (1.27) are the standard-library ML-KEM and ML-DSA. From 1.27 `crypto/x509` and TLS 1.3 accept ML-DSA, and `MLKEM1024` key exchange is available through `CurvePreferences` only. `mpa-cryptography`, if installed, has the migration order and the key and signature sizes.
- Require 1.27.4 or 1.26.11. Security fixes after 1.27.0 are in 1.27.2 (the go command, `crypto/tls`, `html/template`, `net/http`, `net/textproto`, `os`), 1.27.3 (`crypto/x509`), and 1.27.4 (cgo, the go command, the compiler, the linker, `net/http`). Go 1.26 has the same fixes in 1.26.9, 1.26.10, and 1.26.11; 1.25 and older receive none.
- Laravel for Go (also written Laravel Go) is the module `go.laravel.com`, a beta that needs Go 1.27: a release before 1.0 can break APIs and configuration. The application's own module is always named `app`. Do not write its API from memory of Laravel for PHP or of another Go framework. Read the guides that the module bundles for the version in `go.mod`: the application's `writing-laravel-go-apps` skill gives the command that prints their directory, and `documentation.md` there is the index. Upgrade in the order of the application's `upgrading-laravel-go` skill: note the installed version; raise `go.laravel.com` in `go.mod` and run `go mod tidy`; read `docs/upgrade.md` of the new version in full; apply every section newer than the old version, oldest first; then run `gofmt`, `go vet ./...`, `go test ./...`, and `go run . route:list`.

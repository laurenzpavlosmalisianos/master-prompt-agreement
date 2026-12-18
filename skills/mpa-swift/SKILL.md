---
name: mpa-swift
description: "Swift release changes through 6.4, the Model Context Protocol Swift SDK 1.0, and checks that are easy to miss. Use for any work on Swift code: concurrency and actor isolation, Codable and SwiftData models, tests, SwiftPM plugins, MCP servers or clients in Swift, or a language-mode or toolchain upgrade."
---

# Swift and Apple platforms

Current to Swift 6.4.4 and the Model Context Protocol Swift SDK 1.0.0. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://raw.githubusercontent.com/swiftlang/swift/main/CHANGELOG.md, https://github.com/swiftlang/swift/releases, https://github.com/modelcontextprotocol/swift-sdk/blob/main/CHANGELOG.md) before relying on this file.

- In Swift 6 mode, or with the `DynamicActorIsolation` upcoming feature, the compiler adds run-time checks of actor isolation where Objective-C or pre-concurrency code calls in, including synchronous isolated witnesses of `@preconcurrency` protocol conformances, so a delegate method or callback that arrives off the expected actor traps. A clean build does not show these entry points are safe; after raising the language mode or enabling the feature, exercise them.
- 6.4: a `Task { try ... }` whose result is neither stored nor explicitly ignored warns (`NoUseUnstructuredThrowingTask`), because the unstructured task initializers now use typed throws. A closure can no longer refer to a local variable declared below it from a `lazy` variable or a macro-rewritten initializer, nor to a local computed variable declared below it. With library evolution, module interfaces use module selectors by default, and the flags that worked around name collisions there can go. `defer` may contain `await`, and `withTaskCancellationShield` lets cleanup run to completion in a cancelled task.
- 6.3: `Span.bytes`, `MutableSpan.mutableBytes`, and the generic `OutputRawSpan.append()` methods are `@unsafe`, which shows under strict memory safety. `DecodingError` and `EncodingError` descriptions changed their text, so a test that compares them needs updating. `Module::name` picks a declaration from a named module.
- Actor methods interleave at every `await`, so state read before a suspension may differ after it. Restore invariants before suspending, re-check state on resuming, and let concurrent callers await one in-flight task rather than each repeating the work.
- Give every unstructured task an owner and cancellation path; `Task.detached` drops actor context and priority.
- A SwiftData or Core Data model change is a data migration: add a migration plan and test upgrades from shipped schemas.
- Keep unsafe pointers inside scoped closures and state ownership and nullability across C/Objective-C bridges.
- SwiftPM plugins, macros, and package build tools run code on the build machine.
- Swift Testing runs tests concurrently inside one process unless told otherwise; XCTest's default is sequential. Isolate shared statics, files, and `UserDefaults`; `.serialized` orders only the tests inside the suite it marks, not that suite against others. In suites mixing both frameworks, confirm with a deliberately failing probe that a failure under either fails the run.

## Model Context Protocol Swift SDK

Protocol rules, such as the 2026-07-28 revision and confirmation before consequential tool calls, are in `mpa-agent-inputs`; these entries are the Swift API.

- 1.0.0 needs Swift 6.2.3 or later and, on Apple platforms, macOS 15, iOS 18, watchOS 11, tvOS 18, or visionOS 2. Depend on it with `.upToNextMajor(from: "1.0.0")`; a release candidate is used only when named exactly. One `Server` and one `Client` serve the 2026-07-28 revision alongside the `initialize`-based revisions.
- 1.0.0 removes the 0.12 names behind unavailable markers with fix-its, so code written from 0.x examples fails to build: `setHandler(for:_:)` replaces `withMethodHandler`, `addNotificationHandler(for:_:)` replaces `onNotification(_:handler:)`, a `Server.AdmissionCheck` passed to `Server.init` replaces `initializeHook` on `start`, `meta` replaces `_meta` in Swift (the JSON key is unchanged), handler context comes as a parameter instead of `Server.currentHandlerContext`, and intervals are `Duration`. Follow the package's migration guide rather than recalled 0.x code.
- The SDK checks that tool and elicitation arguments decode to the declared types, not that they meet the schema's bounds, patterns, or enums, including `@Guide` constraints from Foundation Models tools. Check ranges, counts, and allowed values in the handler.
- 1.0.0 tightens client defaults: a sampling handler sees `includeContext` capped by `Client.Configuration.maximumContextInclusion`, which defaults to `.none`; authorization server metadata with a mismatched `issuer` fails; an OAuth address a remote server names may not be on a loopback host; and `HTTPClientTransport` sends `Authorization`, `Cookie`, and `Mcp-Session-Id` only on same-origin redirects and refuses `https` to `http` and remote-to-loopback redirects. Raise `maximumContextInclusion` or set `endpointOverrides` only for a named need, never to make an error go away.
- `Server.Configuration.isStrict` defaults to `false`, so an `initialize`-based client can call methods before `initialize`. Behind `StatelessHTTPServerTransport`, handlers get no client information or capabilities for those clients; route them to `StatefulHTTPServerTransport` where a handler depends on either.

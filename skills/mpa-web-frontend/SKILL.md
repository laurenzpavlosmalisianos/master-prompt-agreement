---
name: mpa-web-frontend
description: "Checks for website frontend verification, accessibility, and DOM security. Use when building or changing HTML, forms, ARIA/WCAG, CSS layout, iframes, XSS sanitization, or checking rendered pages, DOM output, or responsive behaviour."
---

# Web frontend

Where a standards, ARIA, or browser-support detail decides something, check the current HTML Standard, WAI-ARIA guidance, and compatibility data. One engine's release notes are not cross-browser support. Say so when a change relies on an origin trial, a flagged feature, or a feature of a single engine.

## Rendered result

- Check overlap, clipping, text leaving its container, invisible text, broken images, console errors, and failed requests. Test horizontal overflow at supported widths (`scrollWidth <= clientWidth`) and do not hide it with `overflow-x: hidden` on the root.
- Full-page screenshots of lazy-loaded, scroll-driven, canvas, or WebGL pages often show blank bands. Capture settled viewport slices and confirm lower content rendered.

## Accessibility and CSS

- A clean automated audit is not conformance. Test keyboard operation, visible and unobscured focus, accessible name, role, and value, reflow at 320 CSS pixels, 200% zoom, text-spacing overrides, target size, reduced motion, and forced colours. Content shown on hover or focus must be dismissible, hoverable, and persistent. Nothing flashes more than three times in any one second, the impact frames and hit flashes of an animation included.
- Move focus into overlays and dynamic content, restore it on dismissal, and give focus a sensible destination when the focused element is removed.
- Screen readers voice changes to a live region that is already in the page and often skip one that arrives holding its message. Add the region empty, ideally in the initial markup, and set its content only after assistive technology has had time to register it.
- Choose `alt` by the image's role: empty for decoration, the action or destination for a functional image.

## Interaction and failure

- Perceived latency follows the first visible response, not completion. Aim to answer every action within about 100 milliseconds with a pressed or busy state, and show progress when the result takes longer than a second. What decides is Interaction to Next Paint for real visitors, where 200 milliseconds or less at the 75th percentile counts as good; before release, measure on a throttled connection and a slow device, not on the development machine.
- Where the interface shows a change before the server confirms it (optimistic UI), test the refusal and the race: the change is rolled back visibly with the reason, a retry cannot apply it twice, and a late response to an older request does not overwrite newer state.
- Test the degraded page: script blocked or failed, a third-party host unreachable, the network lost after loading, a feature the browser lacks. Under graceful degradation the content stays readable and the primary action works or says why it cannot; a blank page or a control that does nothing is a defect.
- A public page holds no plain HTTP URL in links, form actions, redirects, or embedded resources. Browsers block or upgrade mixed content, and Chrome asks the user by default before it opens a plain HTTP page on a public host.

## Untrusted markup and scripts

- Signing keys and long-lived credentials do not go in `localStorage`, `sessionStorage`, IndexedDB, or cookies readable by script.
- Do not remove an existing `rel` on `target="_blank"` links; add `noreferrer` only to suppress the referrer on purpose.
- Do not rely on character or syntax blocklists (regex or WAF filters) to prevent XSS, because compact payloads run without spaces, quotes, or parentheses; use context-aware output encoding, a parser-based HTML sanitizer for allowed markup, strict nonce- or hash-based CSP, and Trusted Types where supported.
- On pages that collect payment or authentication credentials, isolate sensitive inputs (for example in hosted payment frames), enforce strict `script-src` and Subresource Integrity for third-party scripts, and do not assume `connect-src` alone stops a compromised script from exfiltrating data (for example over WebRTC data channels).

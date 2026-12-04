---
name: mpa-seo
description: "Checks for search indexing. Use when changing robots.txt, noindex, canonical URLs, redirects, sitemaps, hreflang, page metadata, or structured data, or when diagnosing why pages are not indexed."
---

# Search indexing

Search engine behaviour, eligibility rules, and crawler policies differ by provider and change often. Where a decision turns on one, check that provider's current official documentation, and do not carry one provider's guidance over to another.

## Crawling and indexing

- Important pages need ordinary `<a href>` links and content that anonymous visitors receive; for JavaScript applications, check real URLs, server status codes, and rendered output, and put the canonical in the served HTML. Do not serve `noindex` on a page that script is meant to make indexable; a crawler may skip rendering a page that arrives with it.
- Content that loads only after a click or a scroll event is missing for a crawler that renders a page without interacting with it, as Google's does. Load it when it enters the viewport, or serve it in the HTML.
- Canonical elements, sitemaps, hreflang annotations, and internal links name the same final HTTPS URL for a page, and every other variant (plain HTTP, the other host name, the other trailing-slash form) answers with one permanent redirect to it. Signals that disagree leave the choice of canonical to the search engine.
- Replaced content gets a direct permanent redirect, kept as long as possible, and at least a year after a site move; removed content with no equivalent returns 404 or 410, not a "not found" page with HTTP 200 (soft 404).
- Search crawlers, training crawlers, and user-triggered fetchers can follow different robots rules, and some providers set generative-AI use in account settings as well as `robots.txt`; check each user agent and setting.

## Link text, metadata, and structured data

- Link text, titles, and headings carry the words for what the target holds (information scent): visitors and crawlers judge a target by them. A link that reads "here" or "more" gives neither anything to judge by, and the target has to deliver what its label promised.
- For generative search features, ordinary requirements apply: indexable, snippet-eligible, useful visible content. Do not present `llms.txt`, special markup, or separate rewrites for answer engines as requirements unless that provider's current documentation says so.

## Claims

- Do not promise rankings, traffic, or crawl timing.
- A traffic change coinciding with a provider update is a lead, not a cause.
- State each proposed change as a hypothesis with a baseline date, the URL set, the exact change, how it is validated, and when to look again. A missing report is not a measured zero.
- Label each conclusion as confirmed, likely, or hypothesis.

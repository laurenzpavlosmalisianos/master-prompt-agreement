---
name: mpa-seo
description: "Checks for search indexing. Use when changing robots.txt, noindex, canonical URLs, redirects, sitemaps, hreflang, page metadata, or structured data, or when diagnosing why pages are not indexed."
---

# Search indexing

Search engine behaviour, eligibility rules, and crawler policies differ by provider and change often. Where a decision turns on one, check that provider's current official documentation, and do not carry one provider's guidance over to another.

## Crawling and indexing

- Check important URLs as an anonymous visitor, comparing the initial HTML, rendered content, status code, and ordinary `<a href>` links. Where a target crawler does not execute JavaScript, serve the primary content and links in the initial response. Put the canonical in the served HTML. A crawler may skip rendering a page that arrives with `noindex`.
- Content that loads only after a click or a scroll event is missing for a crawler that renders a page without interacting with it, as Google's does. Load it when it enters the viewport, or serve it in the HTML.
- Canonical elements, sitemaps, hreflang annotations, and internal links name the same final HTTPS URL for a page, and every other variant (plain HTTP, the other host name, the other trailing-slash form) answers with one permanent redirect to it. Signals that disagree leave the choice of canonical to the search engine.
- Replaced content gets a direct permanent redirect, kept as long as possible, and at least a year after a site move; removed content with no equivalent returns 404 or 410, not a "not found" page with HTTP 200 (soft 404).
- Check the applicable `robots.txt` group for each intended crawler, including the `*` fallback, and check provider settings for search, training, and user-triggered retrieval separately. Verify that CDN rules, challenges, authentication, and rate limits permit the intended access. Verify crawler identity by the provider's documented method before granting exceptions.
- When serving different representations of one URL, keep their substantive information consistent. Test generated versions for changed prices, units, specifications, and conditions. Include the selecting request headers in `Vary` and verify the effective cache key, or use separate URLs or prevent storage of all variants with `Cache-Control: no-store`. Request the variants in both orders through the deployed cache.

## Link text, metadata, and structured data

- Link text, titles, and headings carry the words for what the target holds (information scent): visitors and crawlers judge a target by them. A link that reads "here" or "more" gives neither anything to judge by, and the target has to deliver what its label promised.
- Check the provider's documented eligibility requirements for generative search. Keep structured data consistent with visible content and validate it for the intended feature. Do not assume special markup, `llms.txt`, or separate machine-readable pages are required or improve citation rates.
- Preserve the original publication date. Keep visible dates and structured dates consistent, and update modification dates and sitemap `lastmod` only for significant changes to the page.
- Do not hide instructions or content to manipulate search rankings or generated answers, or mass-produce pages for that purpose. Review generated copy and metadata for factual accuracy before publication.

## Claims

- Do not promise rankings, traffic, or crawl timing.
- A traffic change coinciding with a provider update is a lead, not a cause.
- State each proposed change as a hypothesis with a baseline date, the URL set, the exact change, how it is validated, and when to look again. A missing report is not a measured zero.
- Label each conclusion as confirmed, likely, or hypothesis.
- Measure mentions, citations, referral visits, and conversions separately. For generated answers, repeat comparable queries across the same engines, locales, and search features. Use unchanged pages or queries for comparison where possible, and report variability and changes in measurement coverage.

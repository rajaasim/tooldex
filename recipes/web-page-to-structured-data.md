# Web page → structured data

**Intent:** pull fields out of a page, choosing the cheapest tool that works.

**Tools:** `curl` + `beautifulsoup` → escalate to `playwright`; `scrapy` at scale

1. Static page: `curl -sS https://example.com/page -o page.html`, parse with
   Beautiful Soup / lxml selectors. No browser, no JS.
2. JS-rendered or login-walled: Playwright, wait for the selector that proves
   content loaded, then read DOM text — do not screenshot-and-OCR what the
   DOM already says.
3. Many pages, same shape: Scrapy spider with item pipelines; respect
   robots/rate limits.
4. **Verify:** record count and a few known fields match the live page;
   empty-string fields are counted, not silently shipped; re-run is
   idempotent (same input → same output file).

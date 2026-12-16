<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Browser & Web

Browser automation, scraping, HTTP, web extraction.

**Intents:** drive a real browser; scrape or extract web data; call an HTTP API; screenshot or PDF a page

| Tool | In → out | Interface |
|---|---|---|
| Beautiful Soup (`beautifulsoup`) | HTML/XML string → extracted fields/tree | library |
| Cheerio (`cheerio`) | HTML string → extracted fields | library |
| curl (`curl`) | URL + options/body → response body/headers, file | cli, library |
| HTTPie (`httpie`) | method + URL + items → formatted response | cli |
| HTTPX (`httpx`) | URL + params/body → response object/JSON | library |
| Inbrowse (`inbrowse`) | URL or document/media file → Markdown/JSON/text, screenshot PNG, PDF | cli, mcp, api |
| Meilisearch (`meilisearch`) | JSON documents + query → ranked hits JSON | api, service, cli |
| Moli (`moli`) | URL → Markdown/HTML/JSON, screenshot, PDF | cli, api |
| OpenSearch (`opensearch`) | JSON documents + query DSL → hits/aggregations JSON | api, service |
| Playwright (`playwright`) | URL + actions → DOM text, screenshot PNG, PDF | library, cli, mcp |
| Puppeteer (`puppeteer`) | URL + JS actions → DOM, screenshot, PDF | library |
| Requests (`requests`) | URL + params/body → response object | library |
| Scrapy (`scrapy`) | start URLs + spider rules → JSON/CSV items | cli, library |
| Selenium WebDriver (`selenium`) | URL + locators/actions → DOM text, screenshot | library |
| spider (Rust crawler) (`spider`) | seed URLs → pages HTML/text, links | library |
| Typesense (`typesense`) | collection schema + JSON docs + query → ranked hits JSON | api, service |
| wget (`wget`) | URL → downloaded files | cli |

### Beautiful Soup (`beautifulsoup`)

Parse fetched HTML/XML and extract fields with selectors; no fetching, no JS.

- **Reach for it when:** extract links/text/tables from HTML you already have; parse malformed HTML forgivingly
- **Interface:** library
- **In → out:** HTML/XML string → extracted fields/tree
- **Install:** `pip install beautifulsoup4`
- **Usage:** `from bs4 import BeautifulSoup; soup = BeautifulSoup(html, 'html.parser')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** scrapy, cheerio
- **Verify:** extracted count/sample values match the page by eye
- **License:** MIT · **Docs:** https://beautiful-soup-4.readthedocs.io/ · checked 2026-12-16

### Cheerio (`cheerio`)

jQuery-style HTML parsing in Node; fast server-side extraction.

- **Reach for it when:** extract from HTML in Node without a browser
- **Interface:** library
- **In → out:** HTML string → extracted fields
- **Install:** `npm i cheerio`
- **Usage:** `import * as cheerio from 'cheerio'; const $ = cheerio.load(html);`
- **Constraints:** headless n/a · GPU none · network none · node
- **Alternatives:** beautifulsoup, playwright
- **Verify:** selector counts match expected page structure
- **License:** MIT · **Docs:** https://cheerio.js.org/ · checked 2026-12-16

### curl (`curl`)

HTTP/API client CLI: requests, downloads, headers, auth, debugging.

- **Reach for it when:** call an API once, exactly; download a file; debug headers/TLS
- **Interface:** cli, library
- **In → out:** URL + options/body → response body/headers, file
- **Install:** `apt install curl (usually preinstalled)`
- **Usage:** `curl -sS https://example.com`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** httpie, httpx, wget
- **Verify:** HTTP status checked explicitly (-f or %{http_code}); body parsed, not eyeballed
- **License:** curl license (MIT-style) · **Docs:** https://curl.se/docs/manpage.html · checked 2026-12-16

### HTTPie (`httpie`)

Human-friendly HTTP CLI; JSON bodies and formatted responses for API testing.

- **Reach for it when:** test an API interactively with readable output
- **Interface:** cli
- **In → out:** method + URL + items → formatted response
- **Install:** `pip install httpie (or brew install httpie)`
- **Usage:** `http PUT example.org name=John`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** curl
- **Verify:** status and JSON fields asserted, e.g. piped to jq
- **License:** BSD-3-Clause · **Docs:** https://httpie.io/docs/cli · checked 2026-12-16

### HTTPX (`httpx`)

Python HTTP client, sync + async, HTTP/2 optional; fetch layer for APIs/scraping.

- **Reach for it when:** HTTP calls from Python (sync/async); API integration client
- **Interface:** library
- **In → out:** URL + params/body → response object/JSON
- **Install:** `pip install httpx`
- **Usage:** `import httpx; r = httpx.get('https://example.com'); r.raise_for_status()`
- **Constraints:** headless n/a · GPU none · network required · linux, macos, windows
- **Alternatives:** curl, requests
- **Verify:** raise_for_status + parse body fields
- **License:** BSD-3-Clause · **Docs:** https://www.python-httpx.org/ · checked 2026-12-16

### Inbrowse (`inbrowse`)

Headless browser in Rust for agents (Incord): real JS, own renderer, page/document/media extraction to Markdown/JSON. Proprietary engine, MIT client SDK only.

- **Reach for it when:** fetch/extract pages and documents into model-ready text; agent browsing without Chromium
- **Interface:** cli, mcp, api
- **In → out:** URL or document/media file → Markdown/JSON/text, screenshot PNG, PDF
- **Install:** `download release archive from incord.ai (inbrowse + inbrowse-worker together)`
- **Usage:** `inbrowse fetch https://example.com --dump markdown`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Young project (v0.4.x). OCR needs a separate engine; private/local addresses blocked by default, robots respect opt-in.
- **Alternatives:** moli, playwright
- **Verify:** extracted Markdown contains known page text; screenshot matches page
- **License:** Proprietary engine (MIT client SDK only) · **Docs:** https://www.incord.ai/docs/inbrowse/ · checked 2026-12-16

### Meilisearch (`meilisearch`)

Typo-tolerant instant search engine; single binary, JSON API.

- **Reach for it when:** add fast search to an app; typo-tolerant full-text over JSON docs
- **Interface:** api, service, cli
- **In → out:** JSON documents + query → ranked hits JSON
- **Install:** `curl -L https://install.meilisearch.com | sh`
- **Usage:** `./meilisearch --master-key <key>`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Server process with a data dir; set a master key in production.
- **Alternatives:** typesense, opensearch
- **Verify:** index a known doc, search it, assert it ranks first
- **License:** MIT (enterprise features separate) · **Docs:** https://github.com/meilisearch/meilisearch · checked 2026-12-16

### Moli (`moli`)

Open-source headless browser kernel in Rust for agents (Lexmount): V8 + Servo Stylo, not a Chromium wrapper; CDP/WebDriver endpoint.

- **Reach for it when:** cheap fetch/extract/automate pages for agents; headless browsing without Chromium
- **Interface:** cli, api
- **In → out:** URL → Markdown/HTML/JSON, screenshot, PDF
- **Install:** `release archive from github.com/lexmount/moli/releases (installer script also offered)`
- **Usage:** `moli fetch --dump markdown --wait done https://example.com`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Very young (2026). Not for pixel parity/Canvas/WebGL/media. Robots and private-network blocking OFF by default — SSRF risk with user URLs until enabled; default wait may return before page fetch() completes, use selector waits.
- **Alternatives:** inbrowse, playwright
- **Verify:** extracted text contains known content after selector wait
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/lexmount/moli · checked 2026-12-16

### OpenSearch (`opensearch`)

Distributed search/analytics (Elasticsearch fork): full-text, vector, logs, aggregations.

- **Reach for it when:** search/log analytics at scale; vector + keyword hybrid search
- **Interface:** api, service
- **In → out:** JSON documents + query DSL → hits/aggregations JSON
- **Install:** `docker run -p 9200:9200 opensearchproject/opensearch`
- **Usage:** `curl -k -u admin:<password> https://localhost:9200`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Heavy JVM service; security on by default, RAM/disk tuning matters.
- **Alternatives:** meilisearch, typesense
- **Verify:** cluster health green/yellow and a test doc is searchable
- **License:** Apache-2.0 · **Docs:** https://opensearch.org/ · checked 2026-12-16

### Playwright (`playwright`)

Browser automation for Chromium/Firefox/WebKit; also an MCP server for agents.

- **Reach for it when:** drive a JS-heavy site (login/forms); screenshot/PDF a page; agent browser control via MCP
- **Interface:** library, cli, mcp
- **In → out:** URL + actions → DOM text, screenshot PNG, PDF
- **Install:** `npm i playwright (then: npx playwright install)`
- **Usage:** `npx @playwright/mcp@latest`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Downloads browser builds on install; use --with-deps on Linux CI.
- **Alternatives:** puppeteer, selenium
- **Verify:** assert page title/selector text after navigation, not just no exception
- **License:** Apache-2.0 · **Docs:** https://playwright.dev · checked 2026-12-16

### Puppeteer (`puppeteer`)

Chrome/Chromium (and Firefox) automation over DevTools protocol.

- **Reach for it when:** scrape rendered pages with Chrome; headless Chrome screenshots/PDF
- **Interface:** library
- **In → out:** URL + JS actions → DOM, screenshot, PDF
- **Install:** `npm i puppeteer`
- **Usage:** `import puppeteer from 'puppeteer'; const b = await puppeteer.launch();`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - puppeteer-core skips the bundled Chrome download.
- **Alternatives:** playwright, selenium
- **Verify:** page title/content assertion after load
- **License:** Apache-2.0 · **Docs:** https://github.com/puppeteer/puppeteer · checked 2026-12-16

### Requests (`requests`)

The classic Python HTTP library; simple synchronous API calls.

- **Reach for it when:** simple HTTP from Python
- **Interface:** library
- **In → out:** URL + params/body → response object
- **Install:** `pip install requests`
- **Usage:** `import requests; r = requests.get('https://example.com', timeout=10)`
- **Constraints:** headless n/a · GPU none · network required · linux, macos, windows
  - Always pass timeout=; default waits forever.
- **Alternatives:** httpx, curl
- **Verify:** status_code and parsed JSON fields
- **License:** Apache-2.0 · **Docs:** https://requests.readthedocs.io/ · checked 2026-12-16

### Scrapy (`scrapy`)

Crawling framework: spiders, pipelines, throttling, structured items at scale.

- **Reach for it when:** crawl many pages into structured items; follow links with rules/rate limits
- **Interface:** cli, library
- **In → out:** start URLs + spider rules → JSON/CSV items
- **Install:** `pip install scrapy`
- **Usage:** `scrapy crawl myspider -O items.json`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - No JS rendering by itself; pair with a browser when pages need it. Respect robots/rate limits.
- **Alternatives:** beautifulsoup, playwright
- **Verify:** item count and sample fields match the site; empty-field rate checked
- **License:** BSD-3-Clause · **Docs:** https://docs.scrapy.org/ · checked 2026-12-16

### Selenium WebDriver (`selenium`)

Cross-browser automation standard; legacy/enterprise browser matrices.

- **Reach for it when:** automate many real browsers; legacy web app testing
- **Interface:** library
- **In → out:** URL + locators/actions → DOM text, screenshot
- **Install:** `pip install selenium`
- **Usage:** `from selenium import webdriver; d = webdriver.Chrome(); d.get('https://example.com')`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Selenium Manager fetches drivers/browsers in modern versions.
- **Alternatives:** playwright, puppeteer
- **Verify:** assert title/element text, then quit driver
- **License:** Apache-2.0 · **Docs:** https://selenium.dev · checked 2026-12-16

### spider (Rust crawler) (`spider`)

Rust web crawler/scraper crate: fast concurrent crawling, optional Chrome rendering.

- **Reach for it when:** crawl/scrape sites from Rust; high-concurrency page fetching
- **Interface:** library
- **In → out:** seed URLs → pages HTML/text, links
- **Install:** `cargo add spider`
- **Usage:** `cargo add spider`
- **Constraints:** headless n/a · GPU none · network required · linux, macos, windows
  - Respect robots/rate limits; JS rendering needs its Chrome feature.
- **Alternatives:** scrapy, playwright
- **Verify:** pages fetched count and sample content match site
- **License:** MIT · **Docs:** https://github.com/spider-rs/spider · checked 2026-12-16

### Typesense (`typesense`)

In-memory typo-tolerant search API; faceting and geo search.

- **Reach for it when:** instant search API with facets; search-as-you-type backend
- **Interface:** api, service
- **In → out:** collection schema + JSON docs + query → ranked hits JSON
- **Install:** `docker run -p 8108:8108 typesense/typesense --data-dir /data --api-key=<key>`
- **Usage:** `curl -H 'X-TYPESENSE-API-KEY: <key>' 'http://localhost:8108/collections'`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Index lives in RAM; size the box for the dataset.
- **Alternatives:** meilisearch, opensearch
- **Verify:** create collection, index doc, search returns it
- **License:** GPL-3.0 · **Docs:** https://typesense.org/docs/guide/install-typesense.html · checked 2026-12-16

### wget (`wget`)

Recursive/robust downloading and mirroring over HTTP/FTP.

- **Reach for it when:** mirror a site section; resumable bulk download
- **Interface:** cli
- **In → out:** URL → downloaded files
- **Install:** `apt install wget`
- **Usage:** `wget -r -np -k https://example.com/docs/`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** curl, yt-dlp
- **Verify:** file count/sizes; spot-open downloaded pages offline
- **License:** GPL-3.0 · **Docs:** https://www.gnu.org/software/wget/ · checked 2026-12-16

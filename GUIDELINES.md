# hsnlabs Blog — Project Guidelines & Editorial Rules

## 1. Language Policy: 100% English Only
- All published content, engineering essays, and technical documentation must be written strictly in native, high-grade professional English.
- No Portuguese or mixed language strings are permitted in:
  - Post markdown bodies and titles
  - Post frontmatter metadata (titles, descriptions, categories, tags)
  - UI template components (CTAs, pagination, labels, navigation, search)
  - Machine-readable endpoints (llms.txt, RSS feeds, JSON feeds, schema.org JSON-LD)
  - Footer sitemaps, brand taglines, and metadata
- Target audience: Global C-Suite executives, enterprise CTOs, CIOs, and economic buyers evaluating multi-agent architectures.

## 2. Visual Identity & Design Tokens (Paper Wireframe UI)
- Canvas & Surfaces: Matte E-Paper `#F3F4F1` canvas, `#F8F9F6` inset fill, `#FFFFFF` cards bounded by crisp `1.25px` / `1.5px` `#14181F` ink strokes. Zero drop shadows, zero backdrop blur, and zero crumpled paper overlays.
- Primary Brand Blue: `#52B4FD` with dark ink `#07090E` on primary buttons and widgets.
- Text Cyan / High Contrast: `#0284c7`.
- Hover & Selection Wash: `#D6EEFD` (soft cyan paper tint).
- Geometry: `border-radius: 0` strictly on the square `hsnlabs` carp mark; `8px` on buttons, header icon buttons (`.blog-action-icon`), search inputs (`.search-query`), return buttons (`.article-nav-return-btn`), pagination controls, widget headers, and `blockquote`; `10px` on cards, posts, author portrait (`.author-photo`), callouts, and inline banners; `6px` exclusively on live HTML metadata (`.blog-badge-text`, `.blog-sidebar-tag`, `.footer-rss-chip`, `.footer-llms-chip`, and small avatars). Zero inline `box-shadow` or `border-radius: 0` on overrides. Inline article banners carry zero pills/kickers and strictly a single primary CTA.
- Static Media Invariant (`docs/assets/images/posts/*/cover.webp` and `docs/assets/diagrams/*.png`): Zero encapsulated labels, zero category pills, zero uppercase column kicker badges, zero boxed legend chips, zero footer summary chip rows, and zero fake clickable CTA buttons inside static images, regardless of corner radius (`0px`, `6px`, `8px`, or `9999px`). Use open unboxed typography, thin `1px solid #CBD5E1` hairlines, and open `01`/`02`/`03` indices.
- Typography:
  - Editorial & Display Titles: `Plus Jakarta Sans` (`600`, `700`)
  - Body & Interface: `Inter` (`tabular-nums`)
  - Code, Dates & Telemetry: `JetBrains Mono`

## 3. Layout & Structure
- Homepage (`docs/index.md`): Clean author profile with executive bio, authority proof points, and engineering essays feed. Must never display generic `HOME` page headers or automatic date stamps.
- Pagination: 10 essays per page, rendered client-side with full DOM preservation for search crawler indexing.
- Sidebar: Displays recent posts, categories, and tags with Brand Blue `#52B4FD` widget headers, plus the pinned Technical Leadership widget with Hugo S. Nascimento, Founder & CPTO.
- Article Callout: Every article automatically terminates with the `.founder-callout-card` component prompting executive conversation with Hugo S. Nascimento, Founder & CPTO, rendered dynamically by language.


## 4. Editorial Taxonomy & Pillars
Every essay belongs to one of five canonical English pillars:
1. `Why Agents Fail`: Root causes of PoC failures, integration drift, RAG breakdowns on structured data, and evaluator bias.
2. `Agent Development Life Cycle`: Perimeter isolation, MCP protocols, finite state machines, legacy core integration, and architecture sprints.
3. `Future of Work`: Extinction of manual BPO contracts, collapse of legacy RPA, and death of Tier-1 IT helpdesk.
4. `Agentic Economics`: Unit economics, EBITDA margin protection, BPO replacement matrix, and protocol arbitrage.
5. `Case Studies`: Empirical field deployments, incident post-mortems, autonomous debt collection, and hsnlabs founding thesis.

## 5. Machine Endpoints & SEO Infrastructure
- AI Crawler Index: `https://hsnlabs.ai/blog/llms.txt`
- RSS Feed: `https://hsnlabs.ai/blog/feed_rss_created.xml`
- JSON Feed: `https://hsnlabs.ai/blog/feed_json_created.json`
- XML Sitemap: `https://hsnlabs.ai/blog/sitemap.xml`
- Search Engine Protocol: Automated IndexNow notifications to Bing and WebSub Hub pings.

# Integration roadmap

Implemented: Next.js, React, TypeScript, Motion, Lucide; client-side search and filters. No external services are connected.

## UI
FarmUI, shadcn/ui, Cult UI, Magic UI, Aceternity, Motion Primitives, React Bits, Origin UI and Kibo UI: verify licenses and select source components, unify tokens, avoid redundant runtime dependencies. 21st.dev is a discovery resource.

## Research
Crawl4AI, Firecrawl, Scrapy, Trafilatura, RSSHub and ArchiveBox: isolated worker services with allowlisted targets, robots and rate-limit handling, provenance, SSRF defenses and editorial review.

## Storage and editorial
PostgreSQL, pgvector, Payload CMS, Tiptap, Editor.js, MDX: select one canonical editor and schema; keep draft and published records separate.

## Search
Meilisearch, Typesense and Orama: benchmark on the same corpus; choose primary index, use Orama for optional local search.

## Visualization
ECharts, D3, Nivo, React Flow, Sigma.js, Graphology, MapLibre, TimelineJS, StoryMapJS: load only on relevant pages.

## Intelligence
Transformers.js, spaCy, Ollama, Docling: extraction and classification, never autonomous publication.

## Operations
BullMQ, Valkey, PostHog, Umami, Listmonk, Gotenberg: deploy separately, verify compatibility and consent requirements.

## Acceptance gates
Dependency installation, typecheck, production build, keyboard accessibility, mobile visual review, integration tests, source verification, security review and deployment smoke test. None have been run yet.

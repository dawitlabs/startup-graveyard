import asyncio, os, sys, json
from urllib.parse import urlsplit
from crawl4ai import AsyncWebCrawler

async def main():
    url = sys.argv[1]
    parsed = urlsplit(url)
    allowed = {x.strip().lower() for x in os.environ.get("RESEARCH_ALLOWED_HOSTS", "").split(",") if x.strip()}
    if parsed.scheme != "https" or parsed.hostname not in allowed or parsed.username or parsed.password or parsed.port:
        raise ValueError("Source not allowed")
    if os.environ.get("CRAWLER_NETWORK_ISOLATED") != "yes":
        raise RuntimeError("Configure restricted crawler egress before running")
    async with AsyncWebCrawler() as crawler:
        result = await asyncio.wait_for(crawler.arun(url=url), timeout=90)
        if not result.success:
            raise RuntimeError("Crawl failed")
        final = urlsplit(result.url)
        if final.scheme != "https" or final.hostname not in allowed:
            raise RuntimeError("Unexpected returned source")
        markdown = result.markdown.raw_markdown if hasattr(result.markdown, "raw_markdown") else str(result.markdown)
        print(json.dumps({"url": result.url, "markdown": markdown[:200000], "status": "pending-editorial-review"}))

if __name__ == "__main__":
    asyncio.run(main())

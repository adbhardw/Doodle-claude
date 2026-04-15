"""
Daily News Scheduler
Fetches morning news at 8AM on:
  - Trump posts that move markets / stock-related statements
  - Elon Musk / Twitter (X) deals & announcements
  - AI infrastructure & energy company news
"""

import time
import datetime
import urllib.request
import urllib.parse
import json
import os

# ── CONFIG ──────────────────────────────────────────────────────────────────
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")   # https://newsapi.org  (free tier)
SCHEDULE_HOUR = 8                               # 8 AM local time
SCHEDULE_MINUTE = 0

# Topics mapped to NewsAPI query strings
TOPICS = {
    "Trump & Stocks": (
        '(Trump) AND (stocks OR "stock market" OR "Wall Street" OR tariff OR "executive order" OR economy)'
    ),
    "Elon Musk / Twitter (X) Deals": (
        '(Elon Musk OR "Elon") AND (Twitter OR "X Corp" OR xAI OR Tesla OR SpaceX OR deal OR acquisition)'
    ),
    "AI Infrastructure & Energy": (
        '(AI OR "artificial intelligence") AND '
        '("data center" OR infrastructure OR "energy" OR "power grid" OR "nuclear" OR '
        '"NVIDIA" OR "AMD" OR "Microsoft" OR "Google" OR "Meta" OR "Amazon" OR "OpenAI")'
    ),
}

NEWSAPI_URL = "https://newsapi.org/v2/everything"
# ────────────────────────────────────────────────────────────────────────────


def fetch_articles(topic_name: str, query: str, page_size: int = 5) -> list[dict]:
    """Call NewsAPI and return a list of article dicts."""
    if not NEWS_API_KEY:
        return _mock_articles(topic_name)

    params = urllib.parse.urlencode({
        "q": query,
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "language": "en",
        "apiKey": NEWS_API_KEY,
    })
    url = f"{NEWSAPI_URL}?{params}"

    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            return data.get("articles", [])
    except Exception as exc:
        print(f"  [error fetching '{topic_name}': {exc}]")
        return []


def _mock_articles(topic_name: str) -> list[dict]:
    """Return placeholder articles when no API key is configured."""
    return [
        {
            "title": f"[Set NEWS_API_KEY to fetch live '{topic_name}' stories]",
            "url": "https://newsapi.org",
            "source": {"name": "NewsAPI"},
            "publishedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "description": "Sign up for a free key at https://newsapi.org and set the NEWS_API_KEY env var.",
        }
    ]


def print_section(title: str, articles: list[dict]) -> None:
    width = 72
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)
    if not articles:
        print("  No articles found.")
        return
    for i, art in enumerate(articles, 1):
        pub = art.get("publishedAt", "")[:10]
        src = (art.get("source") or {}).get("name", "Unknown")
        print(f"\n  [{i}] {art.get('title', 'No title')}")
        print(f"      {src}  |  {pub}")
        print(f"      {art.get('url', '')}")
        desc = art.get("description") or ""
        if desc:
            # Wrap description at ~65 chars
            words, line = desc.split(), ""
            for w in words:
                if len(line) + len(w) + 1 > 65:
                    print(f"      {line}")
                    line = w
                else:
                    line = f"{line} {w}".strip()
            if line:
                print(f"      {line}")


def run_briefing() -> None:
    now = datetime.datetime.now()
    print(f"\n{'#' * 72}")
    print(f"  MORNING NEWS BRIEFING  –  {now.strftime('%A, %B %d %Y  %I:%M %p')}")
    print(f"{'#' * 72}")

    for topic_name, query in TOPICS.items():
        articles = fetch_articles(topic_name, query)
        print_section(topic_name, articles)

    print(f"\n{'=' * 72}")
    print("  End of briefing. Have a great day!")
    print(f"{'=' * 72}\n")


def seconds_until_next_run(hour: int = SCHEDULE_HOUR, minute: int = SCHEDULE_MINUTE) -> float:
    """Return seconds until the next occurrence of HH:MM today or tomorrow."""
    now = datetime.datetime.now()
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if target <= now:
        target += datetime.timedelta(days=1)
    return (target - now).total_seconds()


def main() -> None:
    print(f"News Scheduler started. Briefing runs daily at {SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d}.")
    if not NEWS_API_KEY:
        print("  TIP: export NEWS_API_KEY=<your_key>  to get live articles.")
    print("  Press Ctrl+C to stop.\n")

    while True:
        wait = seconds_until_next_run()
        next_run = datetime.datetime.now() + datetime.timedelta(seconds=wait)
        print(f"Next briefing at: {next_run.strftime('%Y-%m-%d %H:%M:%S')}  (sleeping {wait/3600:.1f} h)")
        try:
            time.sleep(wait)
        except KeyboardInterrupt:
            print("\nScheduler stopped.")
            break
        run_briefing()


if __name__ == "__main__":
    # Allow one-shot test run: python news_scheduler.py --now
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--now":
        run_briefing()
    else:
        main()

"""Search commands for feeds and articles."""

import click

from reedly.client import FeedlyClient
from reedly.utils import console, format_timestamp, print_table


@click.group()
def search():
    """Search feeds and articles."""
    pass


@search.command("feeds")
@click.argument("query")
@click.option("--count", "-n", default=20, help="Number of results.")
@click.option("--locale", default=None, help="Locale filter (e.g. en, ko).")
def search_feeds(query, count, locale):
    """Search for feeds by query."""
    client = FeedlyClient()
    params: dict = {"query": query, "count": count}
    if locale:
        params["locale"] = locale

    resp = client.get("/v3/search/feeds", params=params)
    data = resp.json()
    results = data.get("results", [])

    if not results:
        console.print("[dim]No feeds found.[/dim]")
        return

    rows = []
    for feed in results:
        rows.append([
            feed.get("title", "—"),
            feed.get("feedId", ""),
            str(feed.get("subscribers", 0)),
            f"{feed.get('velocity', 0):.1f}",
        ])

    print_table(
        f"Search Results ({len(results)})",
        [("Title", "bold"), ("Feed ID", "dim"), ("Subscribers", ""), ("Velocity", "")],
        rows,
    )


@search.command("articles")
@click.argument("query")
@click.option("--stream-id", "-s", default=None, help="Limit search to a stream.")
@click.option("--count", "-n", default=10, help="Number of results.")
def search_articles(query, stream_id, count):
    """Search for articles by query."""
    client = FeedlyClient()

    if not stream_id:
        profile = client.get("/v3/profile").json()
        stream_id = f"user/{profile['id']}/category/global.all"

    params: dict = {"query": query, "count": count, "streamId": stream_id}

    resp = client.get("/v3/search/contents", params=params)
    data = resp.json()
    items = data.get("items", [])

    if not items:
        console.print("[dim]No articles found.[/dim]")
        return

    rows = []
    for entry in items:
        title = entry.get("title", "No title")[:80]
        origin = entry.get("origin", {}).get("title", "")[:30]
        published = format_timestamp(entry.get("published"))
        rows.append([title, origin, published])

    print_table(
        f"Search Results ({len(items)})",
        [("Title", "bold"), ("Source", "dim"), ("Published", "")],
        rows,
    )

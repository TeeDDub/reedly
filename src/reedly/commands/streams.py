"""Stream reading commands."""

from urllib.parse import quote

import click

from reedly.client import FeedlyClient
from reedly.utils import console, format_timestamp, print_article, print_table


@click.command("read")
@click.argument("stream_id")
@click.option("--count", "-n", default=10, help="Number of articles to fetch.")
@click.option("--unread-only", "-u", is_flag=True, help="Show only unread articles.")
@click.option("--full", "-f", is_flag=True, help="Show full article content.")
def read_stream(stream_id, count, unread_only, full):
    """Read articles from a stream.

    STREAM_ID can be a feed ID, category ID, or tag ID.
    """
    client = FeedlyClient()
    params: dict = {"count": count}
    if unread_only:
        params["unreadOnly"] = "true"

    encoded = quote(stream_id, safe="")
    resp = client.get(f"/v3/streams/contents", params={"streamId": stream_id, **params})
    data = resp.json()
    items = data.get("items", [])

    if not items:
        console.print("[dim]No articles found.[/dim]")
        return

    if full:
        for entry in items:
            print_article(entry)
    else:
        rows = []
        for entry in items:
            unread = "●" if entry.get("unread") else " "
            title = entry.get("title", "No title")[:80]
            origin = entry.get("origin", {}).get("title", "")[:30]
            published = format_timestamp(entry.get("published"))
            rows.append([unread, title, origin, published])

        print_table(
            f"Articles ({len(items)})",
            [("", ""), ("Title", "bold"), ("Source", "dim"), ("Published", "")],
            rows,
        )

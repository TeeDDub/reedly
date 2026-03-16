"""Feed information commands."""

from urllib.parse import quote

import click

from reedly.client import FeedlyClient
from reedly.utils import console


@click.group()
def feeds():
    """Feed information."""
    pass


@feeds.command()
@click.argument("feed_id")
def info(feed_id):
    """Show details for a feed.

    FEED_ID is the Feedly feed ID (e.g. feed/https://example.com/rss).
    """
    client = FeedlyClient()
    encoded = quote(feed_id, safe="")
    resp = client.get(f"/v3/feeds/{encoded}")
    feed = resp.json()

    console.print(f"[bold]Title:[/bold]       {feed.get('title', '—')}")
    console.print(f"[bold]ID:[/bold]          {feed.get('id', '—')}")
    console.print(f"[bold]Website:[/bold]     {feed.get('website', '—')}")
    console.print(f"[bold]Subscribers:[/bold] {feed.get('subscribers', '—')}")
    console.print(f"[bold]Velocity:[/bold]    {feed.get('velocity', '—')} posts/week")
    console.print(f"[bold]Language:[/bold]    {feed.get('language', '—')}")
    desc = feed.get("description", "")
    if desc:
        console.print(f"[bold]Description:[/bold] {desc}")

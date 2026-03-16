"""Subscription management commands."""

from urllib.parse import quote

import click

from reedly.client import FeedlyClient
from reedly.utils import console, print_table


@click.group()
def subscriptions():
    """Manage feed subscriptions."""
    pass


@subscriptions.command("list")
def list_subs():
    """List all subscriptions."""
    client = FeedlyClient()
    resp = client.get("/v3/subscriptions")
    subs = resp.json()

    rows = []
    for sub in subs:
        categories = ", ".join(c.get("label", "") for c in sub.get("categories", []))
        rows.append([
            sub.get("title", "—"),
            sub.get("id", ""),
            categories or "—",
        ])

    print_table(
        f"Subscriptions ({len(subs)})",
        [("Title", "bold"), ("Feed ID", "dim"), ("Categories", "")],
        rows,
    )


@subscriptions.command()
@click.argument("feed_url")
@click.option("--title", "-t", default=None, help="Custom title for the subscription.")
@click.option("--category", "-c", multiple=True, help="Category to assign (can repeat).")
def add(feed_url, title, category):
    """Subscribe to a feed by URL."""
    client = FeedlyClient()
    feed_id = f"feed/{feed_url}" if not feed_url.startswith("feed/") else feed_url

    body: dict = {"id": feed_id}
    if title:
        body["title"] = title
    if category:
        profile = client.get("/v3/profile").json()
        user_id = profile["id"]
        body["categories"] = [
            {"id": f"user/{user_id}/category/{c}", "label": c}
            for c in category
        ]

    client.post("/v3/subscriptions", json=body)
    console.print(f"[green]Subscribed to {feed_id}[/green]")


@subscriptions.command()
@click.argument("feed_id")
def remove(feed_id):
    """Unsubscribe from a feed."""
    client = FeedlyClient()
    encoded = quote(feed_id, safe="")
    client.delete(f"/v3/subscriptions/{encoded}")
    console.print(f"Unsubscribed from {feed_id}")

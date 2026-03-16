"""Marker commands: unread counts, mark read/unread."""

import click

from reedly.client import FeedlyClient
from reedly.utils import console, print_table


@click.command("unread")
def unread_counts():
    """Show unread counts for all feeds and categories."""
    client = FeedlyClient()
    resp = client.get("/v3/markers/counts")
    data = resp.json()

    rows = []
    for item in data.get("unreadcounts", []):
        count = item.get("count", 0)
        if count > 0:
            rows.append([
                item.get("id", ""),
                str(count),
            ])

    rows.sort(key=lambda r: int(r[1]), reverse=True)

    print_table(
        "Unread Counts",
        [("Stream", ""), ("Count", "bold cyan")],
        rows,
    )


@click.command("mark-read")
@click.argument("type", type=click.Choice(["entries", "feeds", "categories"]))
@click.argument("ids", nargs=-1, required=True)
@click.option("--last-read", default=None, help="Timestamp (ms) for feeds/categories.")
def mark_read(type, ids, last_read):
    """Mark entries, feeds, or categories as read.

    TYPE is one of: entries, feeds, categories.
    """
    client = FeedlyClient()
    type_map = {
        "entries": ("entries", "entryIds"),
        "feeds": ("feeds", "feedIds"),
        "categories": ("categories", "categoryIds"),
    }
    action_type, id_key = type_map[type]

    body: dict = {
        "action": "markAsRead",
        "type": action_type,
        id_key: list(ids),
    }
    if last_read and type != "entries":
        body["lastReadEntryId"] = last_read
    elif type != "entries":
        body["asOf"] = int(click.get_current_context().obj or 0) or None
        body.pop("asOf", None)

    client.post("/v3/markers", json=body)
    console.print(f"[green]Marked {len(ids)} {type} as read.[/green]")

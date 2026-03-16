"""Tag/board management commands."""

from urllib.parse import quote

import click

from reedly.client import FeedlyClient
from reedly.utils import console, print_table


@click.group()
def tags():
    """Manage tags (boards)."""
    pass


@tags.command("list")
def list_tags():
    """List all tags."""
    client = FeedlyClient()
    resp = client.get("/v3/tags")
    tag_list = resp.json()

    rows = []
    for tag in tag_list:
        rows.append([
            tag.get("label", "—"),
            tag.get("id", ""),
        ])

    print_table(
        f"Tags ({len(tag_list)})",
        [("Label", "bold"), ("ID", "dim")],
        rows,
    )


@tags.command()
@click.argument("tag_id")
@click.argument("entry_ids", nargs=-1, required=True)
def tag(tag_id, entry_ids):
    """Tag entries with a tag.

    TAG_ID is the full tag ID (e.g. user/<userId>/tag/<name>).
    """
    client = FeedlyClient()
    encoded = quote(tag_id, safe="")
    ids_str = ",".join(quote(eid, safe="") for eid in entry_ids)
    client.put(f"/v3/tags/{encoded}", json={"entryIds": list(entry_ids)})
    console.print(f"[green]Tagged {len(entry_ids)} entries with {tag_id}[/green]")


@tags.command()
@click.argument("tag_id")
@click.argument("entry_ids", nargs=-1, required=True)
def untag(tag_id, entry_ids):
    """Remove a tag from entries."""
    client = FeedlyClient()
    encoded_tag = quote(tag_id, safe="")
    encoded_entries = ",".join(quote(eid, safe="") for eid in entry_ids)
    client.delete(f"/v3/tags/{encoded_tag}/{encoded_entries}")
    console.print(f"Removed tag from {len(entry_ids)} entries.")

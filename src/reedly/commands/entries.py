"""Entry retrieval commands."""

import click

from reedly.client import FeedlyClient
from reedly.utils import print_article


@click.group()
def entries():
    """Get article entries."""
    pass


@entries.command("get")
@click.argument("entry_id")
def get_entry(entry_id):
    """Get a single entry by ID."""
    client = FeedlyClient()
    resp = client.get(f"/v3/entries/{entry_id}")
    entry = resp.json()
    if isinstance(entry, list):
        entry = entry[0]
    print_article(entry)


@entries.command("mget")
@click.argument("ids", nargs=-1, required=True)
def mget_entries(ids):
    """Get multiple entries by IDs."""
    client = FeedlyClient()
    resp = client.post("/v3/entries/.mget", json=list(ids))
    entries_list = resp.json()
    for entry in entries_list:
        print_article(entry)

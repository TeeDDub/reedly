"""Category management commands."""

from urllib.parse import quote

import click

from reedly.client import FeedlyClient
from reedly.utils import console, print_table


@click.group()
def categories():
    """Manage categories (folders)."""
    pass


@categories.command("list")
def list_categories():
    """List all categories."""
    client = FeedlyClient()
    resp = client.get("/v3/categories")
    cats = resp.json()

    rows = []
    for cat in cats:
        rows.append([
            cat.get("label", "—"),
            cat.get("id", ""),
        ])

    print_table(
        f"Categories ({len(cats)})",
        [("Label", "bold"), ("ID", "dim")],
        rows,
    )


@categories.command()
@click.argument("category_id")
def delete(category_id):
    """Delete a category."""
    client = FeedlyClient()
    encoded = quote(category_id, safe="")
    client.delete(f"/v3/categories/{encoded}")
    console.print(f"Deleted category: {category_id}")

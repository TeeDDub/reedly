"""OPML import/export commands."""

from pathlib import Path

import click

from reedly.client import FeedlyClient
from reedly.utils import console


@click.group()
def opml():
    """Import and export OPML files."""
    pass


@opml.command("export")
@click.option("--output", "-o", default="feedly.opml", help="Output file path.")
def export_opml(output):
    """Export subscriptions as OPML."""
    client = FeedlyClient()
    resp = client.get("/v3/opml")
    Path(output).write_text(resp.text)
    console.print(f"[green]Exported OPML to {output}[/green]")


@opml.command("import")
@click.argument("file", type=click.Path(exists=True))
def import_opml(file):
    """Import subscriptions from an OPML file."""
    client = FeedlyClient()
    content = Path(file).read_text()
    client.post(
        "/v3/opml",
        content=content,
        headers={"Content-Type": "text/xml"},
    )
    console.print(f"[green]Imported OPML from {file}[/green]")

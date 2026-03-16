"""Reedly — manage your Feedly from the terminal."""

import click

from reedly.commands.auth import login, logout, whoami
from reedly.commands.categories import categories
from reedly.commands.entries import entries
from reedly.commands.feeds import feeds
from reedly.commands.markers import mark_read, unread_counts
from reedly.commands.opml import opml
from reedly.commands.search import search
from reedly.commands.streams import read_stream
from reedly.commands.subscriptions import subscriptions
from reedly.commands.tags import tags


@click.group()
@click.version_option(package_name="reedly")
def cli():
    """Reedly — manage your Feedly from the terminal."""
    pass


# Auth commands
cli.add_command(login)
cli.add_command(logout)
cli.add_command(whoami)

# Resource groups
cli.add_command(feeds)
cli.add_command(subscriptions)
cli.add_command(categories)
cli.add_command(entries)
cli.add_command(tags)
cli.add_command(search)
cli.add_command(opml)

# Stream reading
cli.add_command(read_stream)

# Markers
cli.add_command(unread_counts)
cli.add_command(mark_read)

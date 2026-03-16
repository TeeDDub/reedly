"""Authentication commands: login, logout, whoami."""

import click

from reedly.client import FeedlyClient
from reedly.config import delete_token, get_token, set_token
from reedly.utils import console


@click.command()
def login():
    """Save a Feedly Developer Access Token."""
    token = click.prompt("Enter your Feedly Developer Access Token", hide_input=True)
    set_token(token.strip())
    console.print("[green]Token saved successfully.[/green]")


@click.command()
def logout():
    """Remove the stored token."""
    delete_token()
    console.print("Token removed.")


@click.command()
def whoami():
    """Show the current authenticated user profile."""
    client = FeedlyClient()
    resp = client.get("/v3/profile")
    profile = resp.json()

    console.print(f"[bold]ID:[/bold]    {profile.get('id', '—')}")
    console.print(f"[bold]Email:[/bold] {profile.get('email', '—')}")
    console.print(f"[bold]Name:[/bold]  {profile.get('fullName', '—')}")
    console.print(f"[bold]Plan:[/bold]  {profile.get('product', '—')}")

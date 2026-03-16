"""Common utilities for formatting and display."""

import re
from datetime import datetime, timezone

from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

console = Console()


def format_timestamp(ts: int | None) -> str:
    if not ts:
        return "—"
    dt = datetime.fromtimestamp(ts / 1000, tz=timezone.utc)
    return dt.strftime("%Y-%m-%d %H:%M")


def html_to_text(html: str | None) -> str:
    if not html:
        return ""
    text = re.sub(r"<br\s*/?>", "\n", html)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip()
    return text


def print_table(title: str, columns: list[tuple[str, str]], rows: list[list[str]]) -> None:
    table = Table(title=title, show_lines=False)
    for col_name, style in columns:
        table.add_column(col_name, style=style)
    for row in rows:
        table.add_row(*row)
    console.print(table)


def print_article(entry: dict) -> None:
    title = entry.get("title", "No title")
    origin = entry.get("origin", {}).get("title", "")
    published = format_timestamp(entry.get("published"))
    url = entry.get("alternate", [{}])[0].get("href", "") if entry.get("alternate") else ""

    console.rule(f"[bold]{title}[/bold]")
    console.print(f"[dim]{origin} · {published}[/dim]")
    if url:
        console.print(f"[link={url}]{url}[/link]")
    console.print()

    content_html = (
        entry.get("content", {}).get("content")
        or entry.get("summary", {}).get("content")
        or ""
    )
    text = html_to_text(content_html)
    if text:
        try:
            console.print(Markdown(text))
        except Exception:
            console.print(text)
    console.print()

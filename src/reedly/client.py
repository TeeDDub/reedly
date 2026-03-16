"""Feedly API HTTP client."""

import sys
import time

import click
import httpx

from reedly.config import get_token

BASE_URL = "https://api.feedly.com"


class FeedlyClient:
    def __init__(self, token: str | None = None):
        self.token = token or get_token()
        if not self.token:
            click.echo("Not authenticated. Run 'feedly login' first.", err=True)
            sys.exit(1)
        self.http = httpx.Client(
            base_url=BASE_URL,
            headers={"Authorization": f"Bearer {self.token}"},
            timeout=30.0,
        )

    def _handle_rate_limit(self, response: httpx.Response) -> None:
        if response.status_code == 429:
            reset = response.headers.get("X-Ratelimit-Reset")
            if reset:
                wait = max(int(reset) - int(time.time()), 1)
                click.echo(f"Rate limited. Waiting {wait}s...", err=True)
                time.sleep(wait)
            else:
                click.echo("Rate limited. Waiting 60s...", err=True)
                time.sleep(60)

    def request(self, method: str, path: str, **kwargs) -> httpx.Response:
        response = self.http.request(method, path, **kwargs)
        if response.status_code == 429:
            self._handle_rate_limit(response)
            response = self.http.request(method, path, **kwargs)
        response.raise_for_status()
        return response

    def get(self, path: str, **kwargs) -> httpx.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> httpx.Response:
        return self.request("POST", path, **kwargs)

    def delete(self, path: str, **kwargs) -> httpx.Response:
        return self.request("DELETE", path, **kwargs)

    def put(self, path: str, **kwargs) -> httpx.Response:
        return self.request("PUT", path, **kwargs)

    def get_paginated(self, path: str, params: dict | None = None, max_items: int | None = None):
        """Yield items from a paginated stream endpoint."""
        params = dict(params or {})
        collected = 0
        while True:
            resp = self.get(path, params=params)
            data = resp.json()
            items = data.get("items", [])
            for item in items:
                yield item
                collected += 1
                if max_items and collected >= max_items:
                    return
            continuation = data.get("continuation")
            if not continuation:
                break
            params["continuation"] = continuation

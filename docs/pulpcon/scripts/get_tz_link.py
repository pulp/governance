#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Create an Every Time Zone share link for an ISO-8601 datetime."""

from __future__ import annotations

import argparse
import html
import re
import sys
from datetime import datetime

import requests


BASE_URL = "https://everytimezone.com"
USER_AGENT = "Mozilla/5.0 (compatible; EveryTimeZoneLink/1.0)"


def parse_datetime(value: str) -> datetime:
    """Parse ISO-8601 input and return it in this machine's local timezone."""
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "datetime must be ISO-8601, e.g. 2026-11-02T09:30:00-03:00"
        ) from exc

    # A naive datetime is interpreted as local time by astimezone(), matching
    # the browser's local timezone when someone uses Every Time Zone.
    return parsed.astimezone()


def csrf_token_from(page: str) -> str:
    match = re.search(
        r'<meta\b[^>]*\bname=["\']csrf-token["\'][^>]*\bcontent=["\']([^"\']+)',
        page,
        flags=re.IGNORECASE,
    )
    if not match:
        raise RuntimeError("Could not find Every Time Zone's CSRF token on the home page")
    return html.unescape(match.group(1))


def extract_share_path(response_body: str) -> str:
    body = html.unescape(response_body).replace(r"\/", "/")
    match = re.search(r"(/s/[A-Za-z0-9_-]+)", body)
    if not match:
        raise RuntimeError(
            "Every Time Zone responded, but the response did not contain a share link"
        )
    return match.group(1)


def create_link(when: datetime, timeout: float = 20) -> str:
    local_time = when.astimezone()
    try:
        with requests.Session() as session:
            session.headers.update({"User-Agent": USER_AGENT})
            page = session.get(BASE_URL + "/", timeout=timeout)
            page.raise_for_status()
            token = csrf_token_from(page.text)

            response = session.post(
                BASE_URL + "/zones/get_link.js",
                data={
                    "_method": "POST",
                    "time": local_time.isoformat(timespec="milliseconds"),
                    "ref_date": local_time.date().isoformat(),
                    "selector": "js-stackLinkButton--top",
                },
                headers={
                    "Accept": "text/javascript, application/javascript, */*; q=0.01",
                    "X-Requested-With": "XMLHttpRequest",
                    "X-CSRF-Token": token,
                    "Origin": BASE_URL,
                    "Referer": BASE_URL + "/",
                },
                timeout=timeout,
            )
            response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Could not request an Every Time Zone link: {exc}") from exc

    return BASE_URL + extract_share_path(response.text)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create an Every Time Zone link for an ISO-8601 datetime."
    )
    parser.add_argument(
        "datetime",
        type=parse_datetime,
        help=(
            "ISO-8601 datetime, preferably with Z or a UTC offset; "
            "without an offset it is treated as local time"
        ),
    )
    args = parser.parse_args()

    try:
        print(create_link(args.datetime))
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

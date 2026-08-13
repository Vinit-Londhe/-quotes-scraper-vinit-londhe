from pathlib import Path

import click
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

from quotes_scraper import storage
from quotes_scraper.auth import login
from quotes_scraper.scraper import scrape_all_pages

# Search for .env in cwd first, then home directory as fallback
load_dotenv(Path.cwd() / ".env") or load_dotenv(Path.home() / ".env")


def _run_scraper(headless: bool) -> tuple:
    """Start browser, log in, scrape all pages, return (page_records, browser)."""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=headless)
        page = browser.new_page()
        try:
            login(page)
            records = scrape_all_pages(page)
        finally:
            browser.close()
    return records


@click.group()
def cli():
    """quotes-scraper — scrape quotes from quotes.toscrape.com."""


@cli.command()
@click.option(
    "--headless/--no-headless",
    default=True,
    show_default=True,
    help="Run the browser in headless mode (hidden) or headed mode (visible).",
)
def backfill(headless: bool):
    """Scrape every available quote and persist all results."""
    click.echo(f"Starting backfill (headless={headless})…")
    fresh = _run_scraper(headless)

    existing = storage.load()
    merged, added = storage.merge(existing, fresh)
    storage.save(merged)

    skipped = len(fresh) - added
    click.echo(
        f"Done.  Found {len(fresh)} quotes on site — "
        f"added {added}, skipped {skipped} duplicates.  "
        f"Total in memory: {len(merged)}."
    )


@cli.command()
@click.option(
    "--headless/--no-headless",
    default=True,
    show_default=True,
    help="Run the browser in headless mode (hidden) or headed mode (visible).",
)
def latest(headless: bool):
    """Append only quotes not already stored in memory."""
    click.echo(f"Checking for new quotes (headless={headless})…")
    fresh = _run_scraper(headless)

    existing = storage.load()
    merged, added = storage.merge(existing, fresh)

    if added == 0:
        click.echo("No new quotes found.")
        return

    storage.save(merged)
    click.echo(
        f"Done.  Added {added} new quote(s).  "
        f"Total in memory: {len(merged)}."
    )


if __name__ == "__main__":
    cli()

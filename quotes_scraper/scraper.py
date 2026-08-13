from __future__ import annotations

from playwright.sync_api import Page

BASE_URL = "https://quotes.toscrape.com"


def scrape_all_pages(page: Page) -> list[dict]:
    """Scrape every quote from every page and return a list of records."""
    records: list[dict] = []
    page_number = 1

    while True:
        url = f"{BASE_URL}/page/{page_number}/"
        page.goto(url)

        quotes = page.query_selector_all(".quote")
        if not quotes:
            break

        for quote_el in quotes:
            text = quote_el.query_selector(".text").inner_text().strip()
            author = quote_el.query_selector(".author").inner_text().strip()
            tag_els = quote_el.query_selector_all(".tag")
            tags = ",".join(t.inner_text().strip() for t in tag_els)

            records.append(
                {
                    "quote": text,
                    "author": author,
                    "tags": tags,
                    "page_number": page_number,
                }
            )

        # Follow the "Next" button if present
        next_btn = page.query_selector("li.next > a")
        if not next_btn:
            break
        page_number += 1

    return records

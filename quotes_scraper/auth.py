import os
from playwright.sync_api import Page


LOGIN_URL = "https://quotes.toscrape.com/login"


def login(page: Page) -> None:
    """Log in to the target website using credentials from environment variables."""
    username = os.environ.get("SCRAPER_USERNAME")
    password = os.environ.get("SCRAPER_PASSWORD")

    if not username or not password:
        raise EnvironmentError(
            "SCRAPER_USERNAME and SCRAPER_PASSWORD must be set in your .env file."
        )

    page.goto(LOGIN_URL)
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("input[type='submit']")

    # Verify login succeeded — the site redirects to "/" and shows a logout link
    if page.url == LOGIN_URL or not page.query_selector("a[href='/logout']"):
        raise RuntimeError(
            "Login failed. Check your SCRAPER_USERNAME and SCRAPER_PASSWORD values."
        )

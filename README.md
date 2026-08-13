# quotes-scraper-vinit-londhe

A small, installable Python package that scrapes quotes from [quotes.toscrape.com](https://quotes.toscrape.com), stores its state locally, and can be operated consistently from the command line.

## Architecture

```
quotes_scraper/
├── auth.py      — logs in to the target site using credentials from .env
├── scraper.py   — paginates through all quote pages with Playwright
├── storage.py   — reads / writes data/memory.csv and deduplicates by quote text
└── cli.py       — Click-based entry point exposing backfill and latest commands
```

Playwright (Chromium) is used for browser automation because the assignment requires authenticating via a login form before scraping, which is straightforward with a real browser driver. Deduplication is keyed on the **quote text** — the same sentence cannot belong to two different authors on this site.

## Assumptions & limitations

- Tested on macOS with Python 3.11. Should work on Linux; Windows paths are untested.
- Requires a Chromium binary downloaded by Playwright (`playwright install chromium`).
- `data/memory.csv` is gitignored so reviewer machines start fresh.

## Installation

### A — Clone and install locally

```bash
git clone https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git
cd -quotes-scraper-vinit-londhe
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e .
playwright install chromium
```

### B — Install directly from GitHub

```bash
pip install "git+https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git"
playwright install chromium
```

## Supplying login credentials

```bash
cp .env.example .env
# Edit .env and set SCRAPER_USERNAME and SCRAPER_PASSWORD
```

The scraper reads these values with `python-dotenv` at startup. Your `.env` file is gitignored and will never be committed.

## Usage

### Backfill — scrape every quote on the site

```bash
quotes-scraper backfill
quotes-scraper backfill --no-headless   # visible browser window
```

### Latest — append only new quotes

```bash
quotes-scraper latest
quotes-scraper latest --no-headless     # visible browser window
```

### Help

```bash
quotes-scraper --help
quotes-scraper backfill --help
quotes-scraper latest --help
```

## Output / memory file

Records are stored in **`data/memory.csv`** (created automatically on first run).

| Field | Description |
|-------|-------------|
| `quote` | Full quote text |
| `author` | Author name |
| `tags` | Comma-separated tags |
| `page_number` | Source page on the website |

## Headless vs headed mode

Both commands accept `--headless` (default) and `--no-headless`.  
Use `--no-headless` to watch the browser navigate the site in real time — useful for debugging.

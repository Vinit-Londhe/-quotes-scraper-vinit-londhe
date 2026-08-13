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

- Tested on macOS with Python 3.11+. Works on Linux. Windows paths are supported but Playwright may require Visual C++ redistributables.
- Requires a Chromium binary downloaded by Playwright (`playwright install chromium`).
- `data/memory.csv` is gitignored so reviewer machines start fresh.

---

## Installation

### A — Clone and install locally

```bash
git clone https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git
cd -quotes-scraper-vinit-londhe
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python3 -m playwright install chromium
```

**Windows**
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -e .
python -m playwright install chromium
```

---

### B — Install directly from GitHub (no cloning)

**macOS**
```bash
pip3 install "git+https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git"
python3 -m playwright install chromium
```

**Linux**
```bash
pip3 install "git+https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git"
python3 -m playwright install chromium
# Linux also needs these system dependencies for Chromium:
python3 -m playwright install-deps chromium
```

**Windows**
```cmd
pip install "git+https://github.com/Vinit-Londhe/-quotes-scraper-vinit-londhe.git"
python -m playwright install chromium
```

---

## Supplying login credentials

### If you cloned the repo
```bash
cp .env.example .env
# Open .env and set SCRAPER_USERNAME and SCRAPER_PASSWORD
```

### If you installed directly from GitHub (no clone)
Create a `.env` file manually in the folder where you will run the command:

**macOS / Linux**
```bash
echo "SCRAPER_USERNAME=admin" > .env
echo "SCRAPER_PASSWORD=admin" >> .env
```

**Windows (Command Prompt)**
```cmd
echo SCRAPER_USERNAME=admin > .env
echo SCRAPER_PASSWORD=admin >> .env
```

**Windows (PowerShell)**
```powershell
"SCRAPER_USERNAME=admin`nSCRAPER_PASSWORD=admin" | Out-File -Encoding utf8 .env
```

> The scraper looks for `.env` in the directory where you run the command. Replace `admin`/`admin` with your actual credentials.

---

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

> **If `quotes-scraper` is not found after install**, Python's bin folder is not in your PATH.
>
> **macOS (system Python fix — run once):**
> ```bash
> echo 'export PATH="/Library/Frameworks/Python.framework/Versions/3.13/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
> ```
> Then retry `quotes-scraper backfill`.
>
> **Or run directly without PATH fix (all platforms):**
> ```bash
> python3 -m quotes_scraper.cli backfill
> python3 -m quotes_scraper.cli latest
> ```

---

## Output / memory file

Records are stored in **`data/memory.csv`** (created automatically on first run in the current working directory).

| Field | Description |
|-------|-------------|
| `quote` | Full quote text |
| `author` | Author name |
| `tags` | Comma-separated tags |
| `page_number` | Source page on the website |

---

## Headless vs headed mode

Both commands accept `--headless` (default) and `--no-headless`.  
Use `--no-headless` to watch the browser navigate the site in real time — useful for debugging.

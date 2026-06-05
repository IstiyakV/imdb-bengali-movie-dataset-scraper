# IMDb Bengali Movie Dataset Scraper

A legacy Python scraping project for collecting Bengali-language feature movie metadata and poster images from IMDb. The project uses Selenium to open IMDb search result pages in Chrome, runs browser-side JavaScript to scroll through each result page, parses the loaded HTML with BeautifulSoup, downloads available poster images, and saves the collected records into CSV files.

This repository is being uploaded now as an archive of an older learning/project work. The code reflects the IMDb page structure and Selenium APIs that were current at the time of development.

## Project Timeline

Based on the local file timestamps in this project:

- Main scraper file: `collectDataset.py` last modified on **18 September 2020 at 12:44**
- Checkpoint CSV files generated on **18 September 2020 from about 12:46 to 15:34**
- Final dataset file `imdb_dataset_bn_movies.csv` last modified on **18 September 2020 at 15:35**
- Project folders and browser driver files were created around **17-18 September 2020**

So the dataset collection work appears to have been completed on **18 September 2020**. These timestamps are preserved here to make it clear that this was an older project, not a newly built scraper.

## Purpose

The purpose of this project was to build a small Bengali movie dataset from IMDb for experimentation, learning, and future machine learning or data analysis work. The collected data can be used for tasks such as:

- Bengali movie metadata analysis
- Poster image collection for computer vision experiments
- Dataset preparation practice
- Web scraping practice with Selenium and BeautifulSoup
- Understanding checkpoint-based scraping workflows

## What The Dataset Contains

The final CSV file is:

```text
imdb_dataset_bn_movies.csv
```

It contains **2,519 collected movie records**. Each row has the following fields:

| Column | Description |
| --- | --- |
| `title` | Movie title from IMDb |
| `imdb_id` | IMDb title ID, for example `tt1961143` |
| `year` | Release year parsed from the search result |
| `genre` | Genre text shown in the IMDb listing |
| `image_url` | Direct poster image URL from IMDb/Amazon media CDN |
| `image_file` | Local poster filename saved inside the `images/` folder |

Example row:

```csv
...EBONG KANNA,tt1961143,2010,Drama,https://m.media-amazon.com/images/M/...,tt1961143.jpg
```

The repository also contains:

- `images/` - downloaded poster images, named by IMDb ID
- `checkpoints/` - per-page checkpoint CSV files written during scraping
- `driver/` - ChromeDriver executables used by the old Selenium script
- `imdb_dataset.csv` - an empty earlier output file
- `geckodriver.log` - old browser-driver log file

## How The Scraper Works

The main script is:

```text
collectDataset.py
```

The scraping process follows these steps:

1. Build an IMDb advanced-search URL for Bengali feature films:

   ```text
   https://www.imdb.com/search/title/?title_type=feature&languages=bn&sort=alpha,asc&start=<START>&ref_=adv_nxt
   ```

2. Open the page with Selenium Chrome WebDriver.

3. Run browser JavaScript with Selenium's `execute_script()` method:

   ```python
   scroll = "window.scrollTo(0,(document.body.scrollHeight/100)*" + str(i) + ")"
   driver.execute_script(scroll)
   ```

   This was used because IMDb result pages lazy-loaded poster images. The script scrolls gradually down the page so the browser loads images before the HTML is parsed.

4. Read the final rendered page HTML with:

   ```python
   driver.page_source
   ```

5. Parse the rendered HTML using BeautifulSoup.

6. Find movie cards with the IMDb listing classes:

   ```python
   soup.findAll('div', attrs={'class': ['lister-item', ' mode-advanced']})
   ```

7. Extract movie title, IMDb ID, year, genre, and poster image URL.

8. Skip movies that only have IMDb's default no-image placeholder.

9. Download poster images into the `images/` directory using `urllib.request.urlretrieve()`.

10. Save each page result into `checkpoints/checkpoint<start>-50.csv`.

11. Save all collected data into `imdb_dataset_bn_movies.csv`.

## Setup Instructions

This is a legacy Python 3.8 project. The original local virtual environment used:

- Python **3.8.0**
- Selenium **3.141.0**
- BeautifulSoup4 **4.9.1**
- tqdm **4.49.0**

Create a new virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install selenium==3.141.0 beautifulsoup4==4.9.1 tqdm==4.49.0
```

Make sure ChromeDriver is available. The original script points to:

```text
driver/chromedriver85.exe
```

That driver was for an old Chrome version. If running the scraper today, update the driver path or install a ChromeDriver version that matches your installed Chrome browser.

## Running The Scraper

From the project root:

```bash
python collectDataset.py
```

Before running, make sure these folders exist:

```text
images/
checkpoints/
driver/
```

The script writes:

- Poster files into `images/`
- Checkpoint CSVs into `checkpoints/`
- Final CSV into `imdb_dataset_bn_movies.csv`

## Important Legacy Notes

IMDb's HTML structure, anti-bot behavior, and search result pages may have changed since 2020. Because of that, the scraper may not run successfully today without updates.

Known modernization points:

- Selenium 3 uses `executable_path`, which is deprecated in newer Selenium versions.
- The hardcoded ChromeDriver file is for an old Chrome release.
- IMDb class names and lazy-loading behavior may have changed.
- The script does not currently add CSV headers.
- The script does not explicitly close the browser driver after each page.
- The script uses a fixed `total_movies = 4174`, which was based on IMDb results at the time.

## Ethical And Usage Notes

This project was created for educational and research practice. If running a scraper against IMDb or any other website today, review the site's current Terms of Use and robots.txt, use reasonable request rates, avoid unnecessary repeated scraping, and prefer official datasets or APIs when available.

## Repository Status

This repository is kept as a historical project archive from September 2020. The existing dataset and images represent what the script collected at that time.

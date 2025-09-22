# atHome Scraper

This is a Python script to scrape property information from the atHome website (https://www.athome.co.jp/).

## Features

- Scrapes building name, room number, price, address, and link to the property page.
- Outputs the data to the console or saves it to a CSV file.

## Requirements

- Python 3
- requests
- beautifulsoup4

You can install the required libraries using pip:

```bash
pip install requests beautifulsoup4
```

## Usage

You can run the script from the command line, providing the atHome URL you want to scrape.

### To print the results to the console:

```bash
python3 athome_scraper.py <URL>
```

**Example:**

```bash
python3 athome_scraper.py "https://www.athome.co.jp/chintai/tokyo/list/"
```

### To save the results to a CSV file:

```bash
python3 athome_scraper.py <URL> [output_filename.csv]
```

**Example:**

```bash
python3 athome_scraper.py "https://www.athome.co.jp/chintai/tokyo/list/" properties.csv
```

## Scraped Data

The script collects the following information for each property:

-   **name**: Building name and room number
-   **price**: Rent price
-   **address**: Address of the building
-   **link**: URL to the property details page

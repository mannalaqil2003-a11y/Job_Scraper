# UCP Job Scraper Pipeline

An end-to-end web scraping and data analysis pipeline built for extracting and analyzing public job board data. This project uses Selenium for dynamic browser interaction and Scrapy for scalable data extraction.

## Pipeline Architecture
* **Phase 1:** Selenium (`selenium_scripts/collect_links.py`) navigates to Canonical's Greenhouse board, handles dynamic scrolling, and extracts target job URLs to `data/raw/job_links.csv`.
* **Phase 2:** Scrapy (`scrapy_project/jobs_scraper/spiders/canonical.py`) consumes the CSV, crawls the individual detail pages, and outputs structured data to `data/final/jobs.csv`.
* **Phase 3:** Pandas (`analysis/analyze_jobs.py`) processes the final dataset to generate hiring insights.

## Technologies Used
* Python 3
* Selenium (Browser Automation)
* Scrapy (Web Crawling)
* Pandas (Data Analysis)
* Git/GitHub (Version Control - Feature Branching Workflow)

## Ethical & Compliance Note
This scraper only targets public, unauthenticated job listings on Greenhouse. It respects reasonable request delays and does not attempt to bypass CAPTCHAs or access private candidate data.

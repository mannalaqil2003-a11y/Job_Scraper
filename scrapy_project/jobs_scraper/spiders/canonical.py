import scrapy
import pandas as pd
from pathlib import Path

class CanonicalSpider(scrapy.Spider):
    name = "canonical"
    
    def start_requests(self):
        # Point Scrapy to the CSV file we generated in Phase 2
        csv_file = Path("../data/raw/job_links.csv")
        
        if csv_file.exists():
            df = pd.read_csv(csv_file)
            # Loop through the URLs and tell Scrapy to visit each one
            for index, row in df.iterrows():
                yield scrapy.Request(
                    url=row['url'], 
                    callback=self.parse, 
                    meta={'title': row['title']} # Pass the title along
                )
        else:
            self.logger.error("Could not find job_links.csv! Make sure Phase 2 ran correctly.")

    def parse(self, response):
        # 1. Job Title
        # Fallback to the title we passed from Selenium if the page structure is weird
        job_title = response.css('h1.app-title::text').get(default=response.meta.get('title')).strip()
        
        # 2. Location
        location = response.css('div.location::text').get(default='Remote/Unspecified').strip()
        
        # 3. Job Description
        # Grab all text from paragraphs and lists in the main content div
        desc_parts = response.css('div#content p::text, div#content li::text').getall()
        description = ' '.join([p.strip() for p in desc_parts if p.strip()])
        
        # 4. Required Skills
        # Job requirements are usually in bullet points (<li> tags)
        skills_list = response.css('div#content ul li::text').getall()
        skills = ', '.join([skill.strip() for skill in skills_list if skill.strip()])
        
        # Yield the final dictionary. This perfectly matches Section 5 of your assignment!
        yield {
            'Job title': job_title,
            'Company name': 'Canonical',
            'Location': location,
            'Department / team': 'Engineering & Data', # Based on our Selenium filter
            'Employment type': 'Full-time', # Standard for Canonical tech roles
            'Posted date': 'Not publicly listed', # Greenhouse does not display posting dates
            'Job URL': response.url,
            'Job description': description,
            'Required skills': skills if skills else "See main description"
        }
import pandas as pd
from collections import Counter
import re

def analyze_data():
    csv_path = "data/final/jobs.csv"
    
    try:
        df = pd.read_csv(csv_path)
        print(f"--- Successfully loaded {len(df)} job postings ---\n")
    except FileNotFoundError:
        print(f"Error: Could not find {csv_path}. Did the Scrapy spider run correctly?")
        return

    # 1. Top Skills
    # Canonical is tech-heavy, so let's look for standard keywords in the descriptions and skills
    keywords = ['python', 'go', 'golang', 'linux', 'kubernetes', 'cloud', 'aws', 'azure', 'c++', 'java', 'ubuntu', 'openstack', 'ceph', 'agile']
    text_data = ' '.join(df['Job description'].fillna('') + ' ' + df['Required skills'].fillna('')).lower()
    
    skill_counts = {}
    for skill in keywords:
        # Use regex to find whole word matches
        matches = len(re.findall(r'\b' + re.escape(skill) + r'\b', text_data))
        if matches > 0:
            skill_counts[skill] = matches
            
    top_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)[:5]

    # 2. Locations with Highest Openings
    top_locations = df['Location'].value_counts().head(3)

    # 3. Companies Posting Highest Relevant Roles
    # Since we strictly scraped Canonical to ensure we had data, this is straightforward.
    top_companies = df['Company name'].value_counts().head(1)

    # 4. Count of Internship, Junior, or Entry-Level positions
    entry_level_keywords = ['junior', 'intern', 'internship', 'entry', 'graduate', 'associate']
    # Check if any of these keywords exist in the job title (case-insensitive)
    pattern = '|'.join(entry_level_keywords)
    junior_roles = df[df['Job title'].str.contains(pattern, case=False, na=False)]
    junior_count = len(junior_roles)

    # 5. Most Common Job Titles
    top_titles = df['Job title'].value_counts().head(5)

    # --- Print the Report ---
    print("### 1. Top Skills Demanded")
    for skill, count in top_skills:
        print(f" - {skill.capitalize()}: {count} mentions")

    print("\n### 2. Top Locations")
    print(top_locations.to_string())

    print("\n### 3. Top Companies Hiring")
    print(top_companies.to_string())

    print("\n### 4. Entry-Level / Junior Roles Available")
    print(f" - Total count: {junior_count} positions found.")

    print("\n### 5. Most Common Job Titles")
    print(top_titles.to_string())

if __name__ == "__main__":
    analyze_data()
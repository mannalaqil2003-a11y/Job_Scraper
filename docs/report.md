# Hiring Trends Analysis Report: Canonical (Data & Engineering)
**Date:** March 2026
**Target:** Canonical (Greenhouse Job Board)

## 1. Use Case & Methodology
This report analyzes active job listings from Canonical's public Greenhouse careers page. Data was collected using a two-step automated pipeline:
1. **Selenium** was used to navigate the dynamic job board, simulate user scrolling, and extract canonical URLs for 'Data' and 'Engineering' roles.
2. **Scrapy** was used to visit each specific job URL and extract structured fields (Title, Location, Company, Description).
Data was processed and analyzed using Python and Pandas.

## 2. Key Findings

* **Top Locations:** 100% of the roles analyzed (25 postings) were listed as **Remote/Unspecified**. This aligns with Canonical's well-known "remote-first" global hiring culture.
* **Top Companies:** Canonical was the sole company analyzed for this specific pipeline run.
* **Seniority & Entry-Level Opportunities:** Out of 25 roles, **0** were explicitly labeled as Junior, Intern, or Entry-Level. This suggests Canonical is currently prioritizing mid-to-senior level hires (e.g., "Engineering Manager", "Staff Software Engineer") for their Data and Engineering teams.
* **Most Common Roles:** The hiring focus is currently heavily tilted towards management and specialized infrastructure. Top titles include:
  * Engineering Manager - Data Platform
  * Engineering Manager - IAM
  * Engineering Manager - MLOps & Analytics
  * Go (Golang) Software Engineer
* **In-Demand Skills:** Based on the extracted titles and role types, **Go (Golang)**, **Data Platforms/MLOps**, and **Identity and Access Management (IAM)** are highly sought-after domains within their current hiring cycle.
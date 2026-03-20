import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def run_scraper():
    print("Initializing Selenium WebDriver...")
    options = webdriver.ChromeOptions()
    
    # Stability flags
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu') 
    
    driver = webdriver.Chrome(options=options)
    target_url = "https://boards.greenhouse.io/canonical"
    
    try:
        driver.get(target_url)
        print(f"Navigated to {target_url}")
        
        # 1. WAIT FOR LISTINGS TO LOAD
        # The new HTML uses <tr class="job-post">
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "job-post"))
        )
        
        # 2. SCROLLING
        print("Scrolling the page to load all elements...")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2) 
        
        # 3. EXTRACTION & FILTERING
        print("Extracting job links...")
        # Find all the table rows with class 'job-post'
        postings = driver.find_elements(By.CLASS_NAME, "job-post")
        
        job_links = []
        for post in postings:
            try:
                # Inside the row, find the <a> tag
                a_tag = post.find_element(By.TAG_NAME, "a")
                
                # The title is in the first <p> tag inside the <a> tag
                # We can also just get the text of the <a> tag, which includes both the title and location
                # But getting just the title text is cleaner
                title_elem = a_tag.find_element(By.CLASS_NAME, "body--medium")
                job_title = title_elem.text
                job_url = a_tag.get_attribute("href")
                
                # Filter specifically for Data or Engineering roles 
                if "data" in job_title.lower() or "engineer" in job_title.lower():
                    job_links.append({
                        "title": job_title,
                        "url": job_url
                    })
            except Exception as e:
                # Safely skip any UI elements that don't match our expected structure
                print(f"Skipped an element due to error: {e}")
                continue
                
        print(f"Extraction complete! Found {len(job_links)} relevant roles.")
        
        # 4. EXPORT TO CSV
        if job_links:
            df = pd.DataFrame(job_links)
            output_file = "data/raw/job_links.csv"
            df.to_csv(output_file, index=False)
            print(f"Success: Saved links to {output_file}")
        else:
            print("No matching roles found.")

    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        driver.quit()
        print("Browser session closed.")

if __name__ == "__main__":
    run_scraper()
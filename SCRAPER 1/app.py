import requests
from bs4 import BeautifulSoup
import csv

def scrape_yc_company_info(company_urls, output_csv="yc_company_data.csv"):
    """
    Scrapes company information from multiple Y Combinator company pages.

    Args:
        company_urls: A list of URLs, each pointing to a YC company's page.
        output_csv: The name of the CSV file to save the scraped data to.
    """

    fieldnames = ['Company Name', 'URL', 'Description', 'Industry', 'Location', 'Social Media (If Found)']  # Adjust as needed

    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for url in company_urls:
            try:
                response = requests.get(url)
                response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

                soup = BeautifulSoup(response.content, 'html.parser')

                # **IMPORTANT:  ADJUST THESE SELECTORS BASED ON YC WEBSITE'S STRUCTURE**
                # You'll need to inspect the HTML source code of the YC company pages
                # and identify the correct CSS selectors or tags to extract the information.

                company_name = soup.find('h1').text.strip()  # Example: Assuming company name is in an <h1> tag
                description = soup.find('p', class_='company-description').text.strip() #Example: Assuming company description is in a <p> tag with class 'company-description'


                # Example: Extracting industry and location (adjust selectors!)
                industry_element = soup.find('span', class_='industry') # Example selector
                industry = industry_element.text.strip() if industry_element else "N/A"

                location_element = soup.find('span', class_='location') # Example selector
                location = location_element.text.strip() if location_element else "N/A"

                # Example: Finding social media links (adjust selectors!)
                social_links = []
                for link in soup.find_all('a'):  # Find all <a> tags
                    href = link.get('href')
                    if href and ("twitter.com" in href or "linkedin.com" in href or "facebook.com" in href):
                        social_links.append(href)
                social_media_str = ", ".join(social_links) # Combines links into a single string

                # Write the data to the CSV file
                writer.writerow({
                    'Company Name': company_name,
                    'URL': url,
                    'Description': description,
                    'Industry': industry,
                    'Location': location,
                    'Social Media (If Found)': social_media_str
                })

                print(f"Successfully scraped data from {company_name} ({url})")

            except requests.exceptions.RequestException as e:
                print(f"Error fetching {url}: {e}")
            except Exception as e:
                print(f"Error processing {url}: {e}")


# Example Usage:
# Replace with the actual URLs of the YC company pages you want to scrape.

company_urls = [
    "https://www.ycombinator.com/companies/red-barn-robotics",  # Replace with a real YC company URL
    "https://www.ycombinator.com/companies/mentra",  # Replace with a real YC company URL
    "https://www.ycombinator.com/companies/blindpay",  # Replace with a real YC company URL
    "https://www.ycombinator.com/companies/vantel",
    "https://www.ycombinator.com/companies/fira",
    "https://www.ycombinator.com/companies/assistant-ui",
    "https://www.ycombinator.com/companies/artifact-2",
    "https://www.ycombinator.com/companies/axal",
    "https://www.ycombinator.com/companies/dex-2",
    "https://www.ycombinator.com/companies/trainloop",

]

scrape_yc_company_info(company_urls)
print("Scraping complete.  Data saved to yc_company_data.csv")
import requests
from bs4 import BeautifulSoup
import csv

def scrape_website(url):
    try:
        print("\n🔍 Connecting to website...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Page title
        title = soup.title.text.strip() if soup.title else "No Title"

        # Extract all visible text
        paragraphs = soup.find_all("p")
        content = [p.text.strip() for p in paragraphs if p.text.strip()]

        # Save to CSV
        with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Page Title", title])
            writer.writerow([])
            writer.writerow(["Content"])

            for line in content:
                writer.writerow([line])

        print("✅ Scraping successful!")
        print("📄 Data saved to scraped_data.csv")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please include http:// or https://")

    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🌐 Dynamic Web Scraper")
    website_url = input("Enter website URL: ")
    scrape_website(website_url)
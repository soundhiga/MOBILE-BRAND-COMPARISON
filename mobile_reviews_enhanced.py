import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# ----------------------------- Config -----------------------------
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
DELAY = 1  # seconds between requests
MAX_PAGES = 50  # max pages to scrape per phone (increase to get more rows)

# List of phones to scrape (Samsung + Apple multiple models)
phones = [
    {"brand": "Samsung", "model": "Galaxy S24 Ultra", "url": "https://www.gsmarena.com/samsung_galaxy_s24_ultra-reviews-12785.php"},
    {"brand": "Samsung", "model": "Galaxy S23 Ultra", "url": "https://www.gsmarena.com/samsung_galaxy_s23_ultra-reviews-12689.php"},
    {"brand": "Apple", "model": "iPhone 15 Pro Max", "url": "https://www.gsmarena.com/apple_iphone_15_pro_max-reviews-12572.php"},
    {"brand": "Apple", "model": "iPhone 14 Pro Max", "url": "https://www.gsmarena.com/apple_iphone_14_pro_max-reviews-12500.php"}
]

# ----------------------------- Scrape Single Page -----------------------------
def scrape_reviews_page(url, brand, model):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to get URL {url}: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    reviews_data = []

    # GSM Arena reviews div
    review_blocks = soup.find_all("div", class_="user-thread")

    for block in review_blocks:
        username_tag = block.find("span", class_="review-user")
        username = username_tag.get_text(strip=True) if username_tag else "Anonymous"

        date_tag = block.find("span", class_="review-date")
        date = date_tag.get_text(strip=True) if date_tag else ""

        rating_tag = block.find("span", class_="rating-stars")
        rating = rating_tag.get("data-rating") if rating_tag else None

        review_text_tag = block.find("p")
        review_text = review_text_tag.get_text(strip=True) if review_text_tag else ""

        if review_text:
            reviews_data.append({
                "brand": brand,
                "model": model,
                "username": username,
                "date": date,
                "rating": rating,
                "review": review_text
            })

    return reviews_data

# ----------------------------- Scrape Multiple Pages -----------------------------
def scrape_all_pages(base_url, brand, model, max_pages=MAX_PAGES):
    all_reviews = []
    for page in range(1, max_pages + 1):
        if page == 1:
            url = base_url
        else:
            url = base_url.replace(".php", f"-p{page}.php")

        print(f"Scraping {brand} {model} - Page {page}")
        page_reviews = scrape_reviews_page(url, brand, model)

        if not page_reviews:
            print("No more reviews found on this page, stopping.")
            break

        all_reviews.extend(page_reviews)
        time.sleep(DELAY)

    return all_reviews

# ----------------------------- Main Scraper -----------------------------
all_reviews = []

for phone in phones:
    reviews = scrape_all_pages(phone["url"], phone["brand"], phone["model"], MAX_PAGES)
    all_reviews.extend(reviews)

# ----------------------------- Save CSV -----------------------------
if all_reviews:
    df = pd.DataFrame(all_reviews)
    df.to_csv("mobile_reviews_500plus.csv", index=False, encoding="utf-8")
    print(f"✅ Saved {len(all_reviews)} reviews to 'mobile_reviews_500plus.csv'")
else:
    print("⚠ No reviews scraped. Check URLs or page structure.")

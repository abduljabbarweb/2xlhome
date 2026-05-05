import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def scrape_page(url):
    """Scrape one page and return list of product dicts"""
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")
    page_products = []

    for item in soup.select(".product-item"):
        name_el = item.select_one(".product-item-link")
        price_el = item.select_one(".special-price .price, .price")
        link = name_el["href"] if name_el else None

        product_name = name_el.get_text(strip=True) if name_el else ""
        product_price = price_el.get_text(strip=True) if price_el else ""

        sku = ""
        # If price is missing, fetch product page and get SKU
        if not product_price and link:
            pr = requests.get(link, headers=HEADERS)
            psoup = BeautifulSoup(pr.text, "html.parser")
            sku_el = psoup.select_one('[itemprop="sku"]')
            sku = sku_el.get_text(strip=True) if sku_el else ""

        page_products.append({
            "Name": product_name,
            "Price": product_price,
            "SKU": sku,
            "Link": link
        })

    return page_products

def scrape_all_pages(category_url):
    """Scrape all pages of a category with pagination"""
    all_products = []
    page = 1

    while True:
        url = f"{category_url}?p={page}"
        print(f"🔎 Scraping page {page} of {category_url} ...")
        products = scrape_page(url)

        if not products:
            break  # stop when no products found

        all_products.extend(products)
        print(f"   → Found {len(products)} products on page {page}")
        page += 1
        time.sleep(1)  # small delay to be polite

    print(f"✅ Total {len(all_products)} products scraped from {category_url}\n")
    return all_products

def get_sheet_name(url):
    """Extract last part of URL for sheet name"""
    clean_url = url.rstrip('/')
    return clean_url.split("/")[-1] or "root"

def save_to_excel(df, sheet_name, filename="oc_home_data.xlsx"):
    """Save a single dataframe to Excel, appending or replacing sheet if exists"""
    mode = "a" if os.path.exists(filename) else "w"
    with pd.ExcelWriter(filename, engine="openpyxl", mode=mode, if_sheet_exists="replace") as writer:
        df.to_excel(writer, index=False, sheet_name=sheet_name[:31])
    print(f"✅ Saved sheet: {sheet_name} into {filename}")

def main():
    # 🟢 Put all your links here (any number, even 100)
    category_links = [
    "https://ochomefurniture.com/ae-en/furniture",
    "https://ochomefurniture.com/ae-en/furniture/bedroom",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating",
    "https://ochomefurniture.com/ae-en/furniture/living-room",
    "https://ochomefurniture.com/ae-en/furniture/dining-room",
    "https://ochomefurniture.com/ae-en/furniture/outdoor",
    "https://ochomefurniture.com/ae-en/furniture/kids-teens",
    "https://ochomefurniture.com/ae-en/furniture/office",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/beds",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/mattresses",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/bedside-tables",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/dressers-mirrors",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/chest-drawers",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/wardrobes",
    "https://ochomefurniture.com/ae-en/furniture/bedroom/stool-ottomans",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/sofas-sofa-sets",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/corner-sofas",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/recliners",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/accentchairs-armchairs",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/ottomans-bean-bags-poufs",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/chaise-benches",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/sofa-beds-day-beds",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/armless-chairs",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/modular-sofas",
    "https://ochomefurniture.com/ae-en/furniture/sofa-seating/3p-fabric-sofas",
    "https://ochomefurniture.com/ae-en/catalog/category/view/s/ottomans/id/11619/",
    "https://ochomefurniture.com/ae-en/furniture/living-room/consoles",
    "https://ochomefurniture.com/ae-en/furniture/living-room/tv-units-cabinets",
    "https://ochomefurniture.com/ae-en/furniture/living-room/book-shelves",
    "https://ochomefurniture.com/ae-en/furniture/living-room/storage",
    "https://ochomefurniture.com/ae-en/furniture/living-room/side-tables",
    "https://ochomefurniture.com/ae-en/furniture/living-room/nest-of-tables",
    "https://ochomefurniture.com/ae-en/catalog/category/view/s/console-tables/id/11583/",
    "https://ochomefurniture.com/ae-en/furniture/dining-room/dinning-chairs",
    "https://ochomefurniture.com/ae-en/furniture/dining-room/chairs-bar-stools",
    "https://ochomefurniture.com/ae-en/furniture/dining-room/dining-bench",
    "https://ochomefurniture.com/ae-en/furniture/dining-room/dining-furniture-sets",
    "https://ochomefurniture.com/ae-en/furniture/dining-room/dining-table",
    "https://ochomefurniture.com/ae-en/furniture/office/office-desks",
    "https://ochomefurniture.com/ae-en/furniture/office/office-chairs",
    "https://ochomefurniture.com/ae-en/homeware",
    "https://ochomefurniture.com/ae-en/homeware/decor-furnishing",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining",
    "https://ochomefurniture.com/ae-en/homeware/home-linen",
    "https://ochomefurniture.com/ae-en/homeware/lighting",
    "https://ochomefurniture.com/ae-en/homeware/outdoor-accessories",
    "https://ochomefurniture.com/ae-en/homeware/general-accessories",
    "https://ochomefurniture.com/ae-en/homeware/household/home-accessories",
    "https://ochomefurniture.com/ae-en/homeware/decor-arts/home-fragrances",
    "https://ochomefurniture.com/ae-en/homeware/household/wall-decor",
    "https://ochomefurniture.com/ae-en/homeware/decor-furnishing/curtains-blinds",
    "https://ochomefurniture.com/ae-en/homeware/household/garden",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry/bathroom-storage",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry/laundry",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry/bathroom-cabinet-mirrors",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry/bathroom-accessories",
    "https://ochomefurniture.com/ae-en/homeware/bath-laundry/tall-hangers",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/table-lining-accessories",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/serveware",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/drinkware",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/storage",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/utility-essentials",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/kitchen-gadgets-utensils",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/dinnerware",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/kitchen-mats",
    "https://ochomefurniture.com/ae-en/homeware/kitchen-dining/all-cookware",
    "https://ochomefurniture.com/ae-en/homeware/home-linen/bed-linen",
    "https://ochomefurniture.com/ae-en/homeware/home-linen/bath-linen",
    "https://ochomefurniture.com/ae-en/homeware/home-linen/cushion-covers",
    "https://ochomefurniture.com/ae-en/homeware/home-linen/floor-coverings",
    "https://ochomefurniture.com/ae-en/catalog/category/view/s/rugs-mats/id/11628/",
    "https://ochomefurniture.com/ae-en/homeware/lighting/table-lamps",
    "https://ochomefurniture.com/ae-en/homeware/lighting/floor-lamps",
    "https://ochomefurniture.com/ae-en/homeware/lighting/pendants-chandeliers",
    "https://ochomefurniture.com/ae-en/homeware/lighting/wall-lamps-1",
    "https://ochomefurniture.com/ae-en/homeware/lighting/accessories",
    "https://ochomefurniture.com/ae-en/kids",
    "https://ochomefurniture.com/ae-en/kids/kids-linen",
    "https://ochomefurniture.com/ae-en/kids/kids",
    "https://ochomefurniture.com/ae-en/catalog/category/view/s/outdoor/id/10314/",
    "https://ochomefurniture.com/ae-en/latest-products"
]


    for link in category_links:
        try:
            sheet_name = get_sheet_name(link)
            print(f"\n🔎 Scraping category: {sheet_name}")
            products = scrape_all_pages(link)
            df = pd.DataFrame(products)
            save_to_excel(df, sheet_name)  # save immediately after scraping each category
        except Exception as e:
            print(f"⚠️ Error scraping {link}: {e}")

if __name__ == "__main__":
    main()

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def scrape_page(url):
    """Scrape one page and return list of product dicts"""
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    page_products = []

    for item in soup.find_all("strong", class_="product name product-item-name"):
        name_tag = item.find("a", class_="product-item-link")
        if not name_tag:
            continue

        name = name_tag.get_text(strip=True)
        link = name_tag["href"]

        # Find price info
        price_box = item.find_next("div", class_="price-box")
        special_price = None
        old_price = None

        if price_box:
            sp_tag = price_box.find("span", class_="special-price")
            if sp_tag:
                special_price = sp_tag.get_text(strip=True)

            op_tag = price_box.find("span", class_="old-price")
            if op_tag:
                old_price = op_tag.get_text(strip=True)

        page_products.append({
            "Name": name,
            "Link": link,
            "Special Price": special_price,
            "Old Price": old_price
        })

    return page_products


def scrape_all_products(base_url):
    """Scrape all pages of a category"""
    all_products = []
    page = 1

    while True:
        url = f"{base_url}?p={page}"
        print(f"🔎 Scraping page {page} of {base_url} ...")
        products = scrape_page(url)

        if not products:  # stop when no products found
            break

        all_products.extend(products)
        page += 1

    return all_products


def get_sheet_name(url):
    """Extract last part of URL for sheet name"""
    clean_url = url.rstrip("/")  # remove trailing slash
    return clean_url.split("/")[-1]  # last part of URL


def save_one_link(link, output_file="products.xlsx"):
    """Scrape one link and save results in a new/existing Excel file"""
    sheet_name = get_sheet_name(link)
    products = scrape_all_products(link)
    df = pd.DataFrame(products)

    # Save to Excel (append new sheet, keep old sheets)
    if os.path.exists(output_file):
        with pd.ExcelWriter(output_file, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
            df.to_excel(writer, sheet_name=sheet_name, index=False)
    else:
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name=sheet_name, index=False)

    print(f"✅ Saved {len(products)} products to sheet: {sheet_name} in {output_file}")


if __name__ == "__main__":
    # 👉 Change this link for each run
    link = "https://ochomefurniture.com/ae-en/latest-products"
    save_one_link(link, "oc_products_missing_special_price_20251008.xlsx")

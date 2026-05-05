import requests
from bs4 import BeautifulSoup
import pandas as pd

def fetch_sku(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    sku_div = soup.find("div", class_="value", itemprop="sku")
    return sku_div.text.strip() if sku_div else None

def main():
    # Example: Replace with your list of URLs
    urls = [
"https://2xlhome.com/ae-en/kur204-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/ium302-wall-paper-10-05x0-53m",
"https://2xlhome.com/ae-en/ium304-wall-paper-10-05x0-53m",
"https://2xlhome.com/ae-en/wil305-wallpaper-106485",
"https://2xlhome.com/ae-en/kur203-wallpaper-104776",
"https://2xlhome.com/ae-en/cab803-wallpaper-112939",
"https://2xlhome.com/ae-en/kos006-wallpaper-104743",
"https://2xlhome.com/ae-en/cab802-wallpaper-112938",
"https://2xlhome.com/ae-en/tri502-wallpaper-102756",
"https://2xlhome.com/ae-en/tri202-wallpaper-102755",
"https://2xlhome.com/ae-en/ium205-wallpaper-104810",
"https://2xlhome.com/ae-en/marquetry-cloud-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/tri203-wallpaper-102754",
"https://2xlhome.com/ae-en/pia701-wallpaper-106757",
"https://2xlhome.com/ae-en/mag107-wallpaper-104724",
"https://2xlhome.com/ae-en/wil407-wallpaper-104829",
"https://2xlhome.com/ae-en/ada705-wallpaper-106423",
"https://2xlhome.com/ae-en/wil402-wallpaper-106486",
"https://2xlhome.com/ae-en/clr105-wallpaper-106529",
"https://2xlhome.com/ae-en/clr104-wallpaper-107501",
"https://2xlhome.com/ae-en/pri804-wallpaper-106820",
"https://2xlhome.com/ae-en/ony507-wallpaper-104737",
"https://2xlhome.com/ae-en/clr103-wallpaper-106528",
"https://2xlhome.com/ae-en/clr102-wallpaper-106527",
"https://2xlhome.com/ae-en/lav602-wall-paper-10-05x0-53m",
"https://2xlhome.com/ae-en/rts601-tamarus-silver-10-05x0-53m",
"https://2xlhome.com/ae-en/soc502-wallpaper-104780",
"https://2xlhome.com/ae-en/kur603-wallpaper-112941",
"https://2xlhome.com/ae-en/ony403-wallpaper-104709",
"https://2xlhome.com/ae-en/lav304-wallpaper-106703",
"https://2xlhome.com/ae-en/lav303-wallpaper-106702",
"https://2xlhome.com/ae-en/lav009-wallpaper-106694",
"https://2xlhome.com/ae-en/ear604-wallpaper-104819",
"https://2xlhome.com/ae-en/ium001-wallpaper-106639",
"https://2xlhome.com/ae-en/wil101-wallpaper-106473",
"https://2xlhome.com/ae-en/ium101-wallpaper-106975",
"https://2xlhome.com/ae-en/ear302-wallpaper-106909",
"https://2xlhome.com/ae-en/gla901-wallpaper-106628",
"https://2xlhome.com/ae-en/lav103-wallpaper-106695",
"https://2xlhome.com/ae-en/wil103-wallpaper-106475",
"https://2xlhome.com/ae-en/eve203-wallpaper-104716",
"https://2xlhome.com/ae-en/oxy104-wallpaper-106746",
"https://2xlhome.com/ae-en/gla002-wallpaper-104814",
"https://2xlhome.com/ae-en/wil505-wallpaper-104828",
"https://2xlhome.com/ae-en/dnvd21030201-panel",
"https://2xlhome.com/ae-en/dnvd20081001-panel",
"https://2xlhome.com/ae-en/dnvd20062204-panel",
"https://2xlhome.com/ae-en/dnvd20022502-panel",
"https://2xlhome.com/ae-en/dnvd20062207-panel",
"https://2xlhome.com/ae-en/dnvd20062208-panel",
"https://2xlhome.com/ae-en/dnvd22062407-panel",
"https://2xlhome.com/ae-en/dnvd22062415-panel",
"https://2xlhome.com/ae-en/dnvd22062417-panel",
"https://2xlhome.com/ae-en/dnvd22062422-panel",
"https://2xlhome.com/ae-en/dnvd20022504-panel",
"https://2xlhome.com/ae-en/dnvd22062409-panel",
"https://2xlhome.com/ae-en/dnvd0085101-panel",
"https://2xlhome.com/ae-en/bali-slate-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/decorative-green-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/lys-curry-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/beautiful-wallpaper-10x0-53-m",
"https://2xlhome.com/ae-en/izumi-sand-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/kagome-indiga-10-05x0-53m",
"https://2xlhome.com/ae-en/jazz-oyster-wallpaper-10-05x0-53-m",
"https://2xlhome.com/ae-en/10037-9-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/rm91307-wallpaper-0-53x10m",
"https://2xlhome.com/ae-en/rm90808-wallpaper-0-53x10m",
"https://2xlhome.com/ae-en/37609-1-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/37609-2-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/naxos-gravel-10-05x0-53m",
"https://2xlhome.com/ae-en/10038-3-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/10040-1-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/37606-4-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/37607-4-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7439",
"https://2xlhome.com/ae-en/10041-4-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/37606-3-wallpaper-0-53x10-05m",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7458",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7436",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7435",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7433",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-057454",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7455",
"https://2xlhome.com/ae-en/wallpaper-24-carati-10-05-x-1-05-7468",
"https://2xlhome.com/ae-en/ta25051-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25021-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25040-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25055-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25052-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25047-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25008-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25006-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25081-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25083-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25074-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/wallpaper-0-53x10-05",
"https://2xlhome.com/ae-en/ta25073-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/ta25082-wall-paper-0-53x10-05m",
"https://2xlhome.com/ae-en/wall-paper-0-53x10-05"
]
    data = []
    for url in urls:
        sku = fetch_sku(url)
        data.append({"link": url, "sku": sku})

    df = pd.DataFrame(data)
    df.to_excel("2xl_skus_output.xlsx", index=False)

if __name__ == "__main__":
    main()

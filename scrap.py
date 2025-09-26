import pandas as pd
import requests
from bs4 import BeautifulSoup

data = []

for page in range(1, 12):
    url = f"https://www.flipkart.com/search?q=mobiles+under+50000&otracker=AS_Query_HistoryAutoSuggest_2_0&otracker1=AS_Query_HistoryAutoSuggest_2_0&marketplace=FLIPKART&as-show=on&as=off&as-pos=2&as-type=HISTORY&page={page}"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "lxml")
    
    box = soup.find("div", class_="DOjaWF gdgoEp")
    if box is None:
        continue

    products = box.find_all("div", class_="KzDlHZ")
    prices = box.find_all("div", class_="Nx9bqj _4b5DiR")
    descriptions = box.find_all("ul", class_="G4BRas")
    reviews = box.find_all("div", class_="XQDdHH")

    for product, price, description, review in zip(products, prices, descriptions, reviews):
        data.append({
            "Product Name": product.text if product else "N/A",
            "Price": price.text if price else "N/A",
            "Description": description.text if description else "N/A",
            "Review": review.text if review else "N/A"
        })

df = pd.DataFrame(data)
# print(df)

df.to_csv("C:/Users/abc/Desktop/data/flipkart_mobiles.csv", index=False)

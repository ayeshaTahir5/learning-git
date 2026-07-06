import requests
from bs4 import BeautifulSoup
import csv

#url = "https://quotes.toscrape.com/" 

url = "https://books.toscrape.com/"
response = requests.get(url)
print(response.status_code) 

soup = BeautifulSoup(response.text, "html.parser")
 
 # QUOTES
# quotes = soup.find("h1") # finds first heading only 

# for q in quotes:
#     print(q.get_text())

# quotes = soup.find_all("div", class_="quote")
# for quote in quotes:
#     text = quote.find("span", class_="text").get_text()
#     author = quote.find("small", class_="author").get_text()
#     print(f"{text} — {author}")


# ---------Books to scrap

books = soup.find_all( "article", class_="product_pod") 

# for book in books:
#     title = book.find("h3").get_text()
#     price = book.find("p", class_="price_color").get_text()
#     print(f"{title}  PRICE: {price}")


# with open("books.csv", "w", newline="", encoding = "utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Book Title", "Price"])
#     for book in books:
#         title = book.find("h3").get_text()
#         price = book.find("p", class_="price_color").get_text()
#         writer.writerow([title, price])


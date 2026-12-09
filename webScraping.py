import requests 

from bs4 import BeautifulSoup

url = "https://shivnandantraders.netlify.app/#our-products"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)


# url = "https://www.amazon.com/Notebooks-Laptop-Computers/b?node=565108"

# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# response = requests.get(url, headers=headers, timeout=15)

# print("Status Code:", response.status_code)

# soup = BeautifulSoup(response.text, "html.parser")

# print(soup.title.text if soup.title else "Title not found")




#First Scrapping a demo bookks.toscrape.com
import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url)

# Check if request was successful
print("Status Code:", response.status_code)

# Convert HTML into a BeautifulSoup object
soup = BeautifulSoup(response.text, "html.parser")

# Extract website title
print("Website Title:", soup.title.text.strip())




#Extract book information from the books 

import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Find all book containers
books = soup.find_all("article", class_="product_pod")

print("Total books found:", len(books))

# Extract information from each book
for book in books:

    # Extract title
    title = book.h3.a["title"]

    # Extract price
    price = book.find("p", class_="price_color").text

    # Extract rating
    rating = book.find("p", class_="star-rating")["class"][1]

    # Print information
    print("-------------------------")
    print("Title:", title)
    print("Price:", price)
    print("Rating:", rating)




#Saving extracted file into CSV
import requests
import csv
from bs4 import BeautifulSoup 

url = "https://books.toscrape.com/"

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

with open("books.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    # CSV column headings
    writer.writerow(["Title", "Price", "Rating"])

    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text

        rating = book.find(
            "p", class_="star-rating"
        )["class"][1]

        writer.writerow([title, price, rating])

print("Scraping completed!")
print("Data saved in books.csv")

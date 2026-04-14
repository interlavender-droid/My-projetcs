import requests
from bs4 import BeautifulSoup
import csv
import time
headers = {
    "User-Agent": "Mozilla/5.0"
}
bookList = []
for i in range(1,51):
    url = f"https://books.toscrape.com/catalogue/page-{i}.html"
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.content, 'lxml')

    books = soup.find_all('article', 'product_pod' )


    for book in books:
        bookName = book.find("h3").find("a")['title']
        rating = book.find("p")['class']
        price = book.find('div', class_='product_price').find('p').text
        bookList.append(
            {'Book name' : bookName,
            'Rating' : rating[1],
            'Price' : price
            })
    time.sleep(1)

        

with open("bookToScrape.csv", 'w', newline='',encoding='utf-8-sig') as myFile:
    writer = csv.DictWriter(myFile,fieldnames=["Book name","Rating","Price"])
    writer.writeheader()
    writer.writerows(bookList)
print(f"Done! Saved {len(bookList)} books to csv")

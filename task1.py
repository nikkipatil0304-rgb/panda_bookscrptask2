
import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Fetch the website content
url = "https://books.toscrape.com/catalogue/page-1.html"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

books_data = []

# 2. Find all book containers
books = soup.find_all('article', class_='product_pod')

for book in books:
    # Extract Title
    title = book.h3.a['title']
    
    # Extract Rating (converts "Three" to "3", etc.)
    rating = book.p['class'][1]
    
    # Extract Price
    price = book.find('p', class_='price_color').text
    
    # Extract Image URL
    img_url = "https://books.toscrape.com/" + book.img['src'].replace('../', '')

    # Append to our list
    books_data.append({
        'Title': title,
        'Rating': rating,
        'Price': price,
        'Image URL': img_url
    })

# 3. Save to CSV using Pandas
df = pd.DataFrame(books_data)
df.to_csv('books_data.csv', index=False)

print("Scraping complete! Data saved to books_data.csv")
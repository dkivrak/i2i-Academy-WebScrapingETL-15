import requests
from bs4 import BeautifulSoup


BASE_URL = "https://books.toscrape.com/"


def scrape_books() -> list[dict]:
    response = requests.get(BASE_URL, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    book_elements = soup.select("article.product_pod")

    books = []

    for book in book_elements:
        title_element = book.select_one("h3 a")
        price_element = book.select_one(".price_color")
        availability_element = book.select_one(".availability")
        rating_element = book.select_one(".star-rating")

        title = title_element.get("title", "").strip()
        price = price_element.get_text(strip=True)
        availability = availability_element.get_text(strip=True)

        rating_classes = rating_element.get("class", [])
        rating = rating_classes[1] if len(rating_classes) > 1 else None

        books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
            }
        )

    return books




    ## I LOVE CODING SO MUCH! YIPPIEEEEEE!!!!
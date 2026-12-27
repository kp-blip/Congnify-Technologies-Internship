
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"


def scrape_books():
    print("\nConnecting to website...")

    try:
        response = requests.get(
            URL,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        print("\n========== BOOK DETAILS ==========")

        for index, book in enumerate(books, start=1):
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").get_text(strip=True)
            availability = book.find(
                "p", class_="instock availability"
            ).get_text(strip=True)

            print(f"\nBook {index}")
            print(f"Title: {title}")
            print(f"Price: {price}")
            print(f"Availability: {availability}")

        print("\nTotal books found:", len(books))

    except requests.RequestException as error:
        print("Website connection error:", error)


def main():
    while True:
        print("\n================================")
        print("     INTERACTIVE WEB SCRAPER")
        print("================================")
        print("1. Scrape Books")
        print("2. Exit")

        choice = input("\nEnter your choice (1-2): ").strip()

        if choice == "1":
            scrape_books()
        elif choice == "2":
            print("\nThank you for using Web Scraper!")
            break
        else:
            print("Invalid choice! Please enter 1 or 2.")


if __name__ == "__main__":
    main()

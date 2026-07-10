from database import count_books, create_books_table, insert_books
from scraper import scrape_books
from transformer import transform_books


def main() -> None:
    print("ETL pipeline started.")

    raw_books = scrape_books()
    print(f"Scraped rows: {len(raw_books)}")

    transformed_books = transform_books(raw_books)
    print(f"Transformed rows: {len(transformed_books)}")

    create_books_table()
    print("Books table is ready.")

    processed_rows = insert_books(transformed_books)
    print(f"Processed database rows: {processed_rows}")

    total_rows = count_books()
    print(f"Total rows in database: {total_rows}")

    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    main()
import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import execute_values


load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def create_books_table() -> None:
    create_table_query = """
    CREATE TABLE IF NOT EXISTS books (
        id SERIAL PRIMARY KEY,
        title VARCHAR(255) NOT NULL UNIQUE,
        price NUMERIC(10, 2) NOT NULL,
        availability VARCHAR(100),
        rating INTEGER,
        scraped_at TIMESTAMPTZ NOT NULL
    );
    """

    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(create_table_query)
    finally:
        connection.close()


def insert_books(dataframe) -> int:
    if dataframe.empty:
        return 0

    insert_query = """
    INSERT INTO books (
        title,
        price,
        availability,
        rating,
        scraped_at
    )
    VALUES %s
    ON CONFLICT (title) DO UPDATE SET
        price = EXCLUDED.price,
        availability = EXCLUDED.availability,
        rating = EXCLUDED.rating,
        scraped_at = EXCLUDED.scraped_at;
    """

    records = [
        (
            row.title,
            float(row.price),
            row.availability,
            int(row.rating),
            row.scraped_at.to_pydatetime(),
        )
        for row in dataframe.itertuples(index=False)
    ]

    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                execute_values(cursor, insert_query, records)
                return len(records)
    finally:
        connection.close()


def count_books() -> int:
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM books;")
            result = cursor.fetchone()
            return result[0]
    finally:
        connection.close()
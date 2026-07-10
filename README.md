# Web Scraping and ETL Pipeline

This project is a standalone Python-based ETL pipeline developed for the i2i Academy Web Scraping & ETL Pipelines assignment.

The application extracts book data from the Books to Scrape website, transforms the raw data using Pandas, and loads the cleaned records into a PostgreSQL database running inside a Docker container.

## Project Features

- Extracts book title, price, availability, and rating
- Uses Requests and BeautifulSoup for web scraping
- Converts scraped data into a Pandas DataFrame
- Cleans price and rating values
- Handles missing values
- Adds an execution timestamp to each record
- Runs PostgreSQL inside Docker
- Inserts and updates records using PostgreSQL
- Prevents duplicate records with a unique constraint
- Prints execution logs and row counts

## Technologies

- Python
- Requests
- BeautifulSoup
- Pandas
- PostgreSQL
- Docker
- psycopg2
- python-dotenv

## Project Structure

    .
    ├── main.py
    ├── scraper.py
    ├── transformer.py
    ├── database.py
    ├── docker-compose.yml
    ├── requirements.txt
    ├── .env
    ├── .gitignore
    └── README.md

## ETL Workflow

1. The scraper retrieves book data from Books to Scrape.
2. The raw data is transferred into a Pandas DataFrame.
3. Prices and ratings are converted into appropriate numeric data types.
4. Missing values are handled and timestamps are added.
5. PostgreSQL is started inside a Docker container.
6. The transformed data is inserted into the books table.
7. Existing records are updated instead of creating duplicates.

## Installation

Create and activate a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install the required packages:

    pip install -r requirements.txt

## Environment Variables

Create a `.env` file with the following values:

    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=books_db
    DB_USER=books_user
    DB_PASSWORD=books_password

## Running PostgreSQL

Start the PostgreSQL container:

    docker compose up -d

Check the running container:

    docker ps

## Running the Application

Run the ETL pipeline:

    python main.py

The terminal output displays:

- Number of scraped rows
- Number of transformed rows
- Number of processed database rows
- Total number of records stored in PostgreSQL

## Idempotency

The title column is defined as unique. When the pipeline is executed multiple times, PostgreSQL uses `ON CONFLICT DO UPDATE` to update existing book records instead of inserting duplicate rows.

## Data Source

The project uses the Books to Scrape website, which is designed for web scraping practice.
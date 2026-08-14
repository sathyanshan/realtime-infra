from datetime import datetime

from faker import Faker
from config.config import settings
from init_data.sql_helper import (
    create_db_engine,
    fetch_facilities,
    insert_facility, insert_customer, fetch_customers,
)

import random

fake = Faker()

def generate_facilities(engine):
    """Generate and persist a starter set of credit facilities.

    ``to_sql`` creates the ``facilities`` table when it is not present and
    appends a new batch when it is.
    """
    facility_count = settings.get("FAKE_DATA.FACILITY_COUNT", 100)
    countries = (
        ("United States", "US", "USD"),
        ("United Kingdom", "GB", "GBP"),
        ("Germany", "DE", "EUR"),
        ("India", "IN", "INR"),
        ("Japan", "JP", "JPY"),
        ("Singapore", "SG", "SGD"),
        ("Australia", "AU", "AUD"),
        ("Canada", "CA", "CAD"),
    )
    facility_types = ("Working Capital", "Trade Finance", "Revolving Credit")

    rows = []
    for sequence in range(1, facility_count + 1):
        country, country_code, currency = random.choice(countries)
        created_at = fake.date_time_between(start_date="-5y", end_date="now")
        modified_at = fake.date_time_between(start_date=created_at, end_date="now")
        bank_code = fake.lexify(text="????").upper()

        rows.append(
            {
                "facility_number": f"FAC{sequence:08d}",
                "facility_name": f"{fake.company()} {random.choice(facility_types)}",
                "country": country,
                "credit_limit_usd": round(random.uniform(100_000, 10_000_000), 2),
                "swift_code": f"{bank_code}{country_code}22{sequence % 1_000:03d}",
                "facility_currency": currency,
                "status": 'O',
                "creationdatetime": created_at,
                "modifydatetime": modified_at,
            }
        )
    insert_facility(engine, rows)
    print(f'Facilities added: {len(rows)}')

def retrieve_facilities(engine):
    facilities = fetch_facilities(engine)
    print(len(facilities))
    return facilities

def generate_customers(engine, facilities):
    rows = []

    relationship_managers = [
        "John Smith",
        "Emma Wilson",
        "David Lee",
        "Priya Sharma",
        "Rajesh Kumar",
    ]

    risk_ratings = [
        "AAA",
        "AA",
        "A",
        "BBB",
        "BB",
        "B",
    ]

    customer_count = settings.get("FAKE_DATA.CUSTOMER_COUNT", 100)
    for i in range(1, customer_count):
        facility = random.choice(facilities)
        now = datetime.now()

        rows.append({
            "customerid": f"CUST{i:06d}",
            "customer_name": fake.company(),
            "facility_number": facility["facility_number"],
            "country": facility["country"],  # Keep customer in same country as facility
            "relationship_manager": random.choice(relationship_managers),
            "risk_rating": random.choice(risk_ratings),
            "status": 'O',
            "creationdatetime": now,
            "modifydatetime": now
        })

    insert_customer(engine, rows)


def retrieve_customers(engine):
    customers = fetch_customers(engine)
    print(len(customers))
    return customers


def main():
    engine = create_db_engine()

    print("Generating facilities...")
    # generate_facilities(engine)

    print("Fetching facilities...")
    facilities = retrieve_facilities(engine)

    print("Generating customers...")
    generate_customers(engine, facilities)

    print("Fetching Customers...")
    retrieve_customers(engine)

    print("Done")


if __name__ == "__main__":
    main()

from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

from init_data.config import settings


def create_db_engine():
    database_url = make_url(settings.get("POSTGRES.URL")).set(
        username=settings.get("POSTGRES.USERNAME"),
        password=settings.get("POSTGRES.PASSWORD"),
    )
    return create_engine(database_url)

facility_insert_sql = text("""INSERT INTO trades.app_facilities (
    facility_number,
    facility_name,
    country,
    credit_limit_usd,
    swift_code,
    facility_currency,
    status,
    creationdatetime,
    modifydatetime
)
VALUES (
    :facility_number,
    :facility_name,
    :country,
    :credit_limit_usd,
    :swift_code,
    :facility_currency,
    :status,
    :creationdatetime,
    :modifydatetime
)
""")

customer_insert_sql = text("""INSERT INTO trades.app_customers (
    customerid,
    customer_name,
    facility_number,
    country,
    relationship_manager,
    risk_rating,
    status,
    creationdatetime,
    modifydatetime
)
VALUES (
    :customerid,
    :customer_name,
    :facility_number,
    :country,
    :relationship_manager,
    :risk_rating,
    :status,
    :creationdatetime,
    :modifydatetime
)
""")

facility_fetch_sql = text(""" SELECT * FROM trades.app_facilities""")

customer_fetch_sql = text("""SELECT * FROM trades.app_customers""")

def insert_facility(engine, rows):
    if not rows:
        return

    with engine.begin() as conn:
        conn.execute(facility_insert_sql, rows)

def fetch_facilities(engine):
    with engine.connect() as conn:
        facilities = conn.execute(facility_fetch_sql).mappings().all()
        return facilities

def insert_customer(engine, rows):
    if not rows:
        return
    with engine.begin() as conn:
        conn.execute(customer_insert_sql, rows)

def fetch_customers(engine):
    with engine.connect() as conn:
        customers = conn.execute(customer_fetch_sql).mappings().all()
        return customers

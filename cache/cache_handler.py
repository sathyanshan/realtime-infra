import redis

from init_data.load_initial_fake_data import retrieve_facilities, retrieve_customers
from init_data.sql_helper import create_db_engine
from config.config import settings

def connect_to_redis():
    password = settings.redis.password
    redis_connection = redis.Redis(host='localhost', port=6379, password=password, decode_responses=True)
    return redis_connection

def push_facility_mapping(redis_connection, customers):
    for customer in customers:
        redis_connection.set(f"cid:{customer.customerid}:facility", customer.facility_number)


def flush_redis(redis_connection):
    redis_connection.flushdb()


def push_facility_details(redis_connection, facilities):
    for facility in facilities:
        redis_connection.hset(f"fac:{facility.facility_number}:details", mapping = {
            "credit_limit_usd": facility.credit_limit_usd,
            "country": facility.country,
        })


def test_redis_fetch(redis_connection, customer):
    facility_number = redis_connection.get(f"cid:{customer.customerid}:facility")
    print(facility_number)
    facility_details = redis_connection.hgetall(f"fac:{facility_number}:details")
    credit_limit_usd = redis_connection.hget(f"fac:{facility_number}:details", "credit_limit_usd")
    print(credit_limit_usd)
    print(facility_details)


def main():
    engine = create_db_engine()
    redis_connection = connect_to_redis()

    print("Fetching facilities...")
    facilities = retrieve_facilities(engine)

    print("Fetching Customers...")
    customers = retrieve_customers(engine)

    print("Pushing Facility Mapping to Redis...")
    push_facility_mapping(redis_connection, customers)

    print("Push Facility details to Redis...")
    push_facility_details(redis_connection, facilities)

    print("Test Fetch from Redis...")
    test_redis_fetch(redis_connection, customers[66])

    print("Flush Redis...")
    #flush_redis(redis_connection)


if __name__ == "__main__":
    main()



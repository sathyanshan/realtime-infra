"""Generate and publish sample confirmed FX trades."""

from datetime import datetime, timedelta, timezone
import random
import uuid

from config.config import settings
from init_data.sql_helper import create_db_engine, fetch_customers
from kafka.generator.producer import KafkaProducer


FX_PAIRS = [
    ("USD", "INR"),
    ("EUR", "USD"),
    ("GBP", "USD"),
    ("USD", "JPY"),
    ("AUD", "USD"),
    ("USD", "SGD"),
    ("EUR", "INR"),
]

TRADE_TYPES = ["SPOT", "FORWARD", "SWAP", "OPTION"]

KAFKA_TIMEOUT = settings.get("kafka.flush_timeout_seconds")

def retrieve_customers(engine):
    return fetch_customers(engine)


def generate_trade(customers):
    """Create one confirmed FX trade for a randomly selected customer."""
    if not customers:
        raise ValueError("Cannot generate a trade without customers")

    buy_currency, sell_currency = random.choice(FX_PAIRS)
    trade_type = random.choice(TRADE_TYPES)
    customer = random.choice(customers)
    trade_date = datetime.now(timezone.utc)
    value_date = trade_date.date() + timedelta(
        days=2 if trade_type in ("SPOT", "FORWARD") else random.randint(7, 365)
    )
    buy_amount = round(random.uniform(10_000, 1_000_000), 2)
    market_rate = round(random.uniform(0.5, 100.0), 6)
    agreed_rate = round(market_rate * random.uniform(0.995, 1.005), 6)
    sell_amount = round(buy_amount * agreed_rate, 2)
    pnl_usd = round((market_rate - agreed_rate) * buy_amount, 2)
    now = trade_date.isoformat()

    return {
        "trade_id": f"T{trade_date.strftime('%Y%m%d%H%M%S%f')}{uuid.uuid4().hex[:8]}",
        "customerid": customer["customerid"],
        "trade_date": now,
        "value_date": value_date.isoformat(),
        "trade_type": trade_type,
        "buy_currency": buy_currency,
        "sell_currency": sell_currency,
        "buy_amount": buy_amount,
        "sell_amount": sell_amount,
        "agreed_rate": agreed_rate,
        "market_rate": market_rate,
        "pnl_usd": pnl_usd,
        "trader_id": f"TRDR{random.randint(1, 50):03d}",
        "status": "CONFIRMED",
        "creation_datetime": now,
        "modify_datetime": now,
    }


def main():
    engine = create_db_engine()

    print("Fetching customers...")
    customers = retrieve_customers(engine)

    topic = settings.get("kafka.topic")
    producer = KafkaProducer()
    val = 0
    try:
        while val < 9000:
            trade = generate_trade(customers)
            producer.produce(topic, trade, key=trade["customerid"])
            pending_messages = producer.flush(KAFKA_TIMEOUT)
            if pending_messages:
                raise RuntimeError(f"{pending_messages} Kafka messages were not delivered")

            print(f"Published trade {trade['trade_id']} to {topic}")
            val = val + 1
    except KeyboardInterrupt:
        print("Stopping trade generator...")


if __name__ == "__main__":
    main()

import json

from pyflink.common import SimpleStringSchema, Types, WatermarkStrategy
from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.connectors.kafka import KafkaSource, KafkaOffsetsInitializer
from pyflink.datastream.functions import FlatMapFunction
from pyflink.datastream.state import ValueStateDescriptor

env = StreamExecutionEnvironment.get_execution_environment()
env.set_parallelism(3)

class RunningTradePerCustomer(FlatMapFunction):
    """Maintain the cumulative bought amount for each customer."""

    def open(self, runtime_context):
        descriptor = ValueStateDescriptor(
            "running_buy_amount",
            Types.DOUBLE(),
        )
        self._running_amount = runtime_context.get_state(descriptor)

    def flat_map(self, value):
        """Emit ``(customerid, cumulative_buy_amount)`` for every trade."""
        customer_id, buy_amount = value
        if not customer_id:
            raise ValueError("A trade must include a customerid")

        current_amount = self._running_amount.value() or 0.0
        current_amount += float(buy_amount)
        self._running_amount.update(current_amount)

        yield customer_id, current_amount


def to_customer_amount(trade_message):
    """Convert a trade JSON message into the customer/amount tuple Flink needs."""
    try:
        trade = json.loads(trade_message)
        return trade["customerid"], float(trade["buy_amount"])
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ValueError(f"Invalid trade message: {trade_message}") from error



source = (
    KafkaSource.builder()
        .set_bootstrap_servers("kafka:9092")
        .set_topics('t_trades')
        .set_group_id("trade-consumer")
        .set_starting_offsets(KafkaOffsetsInitializer.earliest())
        .set_value_only_deserializer(SimpleStringSchema())
        .build()
)

stream = env.from_source(
    source,
    watermark_strategy=WatermarkStrategy.no_watermarks(),
    source_name="Trade Source",
)

customer_trade_amounts = stream.map(
    to_customer_amount,
    output_type=Types.TUPLE([Types.STRING(), Types.DOUBLE()]),
)

running_trade_amounts = customer_trade_amounts.key_by(lambda trade: trade[0]).flat_map(
    RunningTradePerCustomer(),
    output_type=Types.TUPLE([Types.STRING(), Types.DOUBLE()]),
)

customer_trade_amounts.print("Customer trade amounts")
running_trade_amounts.print("Running trade amounts")


if __name__ == "__main__":
    env.execute("trade-consumer")

"""Kafka producer utilities for generated trade events."""

import json
import logging
from typing import Any

from confluent_kafka import Producer

from init_data.config import settings


logger = logging.getLogger(__name__)


class KafkaProducer:
    """Publish JSON-serializable messages to Kafka."""

    def __init__(self, bootstrap_servers: str | None = None) -> None:
        bootstrap_servers = bootstrap_servers or settings.get("kafka.bootstrap_servers")
        if not bootstrap_servers:
            raise ValueError("Kafka bootstrap servers must be configured")

        self._producer = Producer({"bootstrap.servers": bootstrap_servers})

    def produce(self, topic: str, value: Any, key: str | None = None) -> None:
        """Queue a message for delivery and serve pending delivery callbacks."""
        message = value if isinstance(value, str) else json.dumps(value, default=str)
        self._producer.produce(
            topic=topic,
            key=key,
            value=message,
            on_delivery=self._delivery_report,
        )
        self._producer.poll(0)

    def flush(self, timeout: float | None = None) -> int:
        """Wait for queued messages to be delivered; return messages still pending."""
        return self._producer.flush(timeout)

    @staticmethod
    def _delivery_report(error: Any, message: Any) -> None:
        if error:
            logger.error("Kafka delivery failed: %s", error)
        else:
            logger.debug(
                "Delivered message to %s [%s] at offset %s",
                message.topic(),
                message.partition(),
                message.offset(),
            )

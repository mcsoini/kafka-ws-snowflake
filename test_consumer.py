from time import sleep
from kafka import KafkaConsumer
import os

CONNECTOR_NAME = os.getenv('CONNECTOR_NAME')
if not CONNECTOR_NAME:
  raise RuntimeError("CONNECTOR_NAME environment variable is not set")

TOPIC_NAME = f'topic_{CONNECTOR_NAME}'

if __name__ == "__main__":

    print(f"Connecting to Kafka broker at localhost:9092, topic: {TOPIC_NAME}")

    consumer = KafkaConsumer(
        TOPIC_NAME,
        bootstrap_servers="localhost:9092",
        group_id='test_consumer',
        auto_offset_reset='earliest'
    )
    for message in consumer:
        print("===> ", message)
    
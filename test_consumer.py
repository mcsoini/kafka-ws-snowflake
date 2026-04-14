import json
from time import sleep
from kafka import KafkaConsumer, KafkaProducer
consumer = KafkaConsumer(
    'connectsnowflakek',
    bootstrap_servers='localhost:9092',
    group_id='test_consumer',
    #value_deserializer=lambda v: json.dumps(v).encode("utf-8"),
    #auto_offset_reset='earliest'
)

if __name__ == "__main__":

    while True:
        sleep(0.1)
        # consumer print full content of kafka
        poll_results = consumer.poll() # timeout_ms=1000 * 60)
        for partition, messages in poll_results.items():
            for message in messages:
                print("===> ", message)

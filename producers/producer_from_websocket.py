
# TODO: 
# - add ws reconnect logic using on_error and on_close callbacks.
# - add key to messages
# - implement Kafka producer error callback and flush on shutdown.

from kafka import KafkaProducer
import websocket
import os

CONNECTOR_NAME = os.getenv('CONNECTOR_NAME')
if not CONNECTOR_NAME:
  raise RuntimeError("CONNECTOR_NAME environment variable is not set")

KAFKA_BROKER_URL = os.getenv('KAFKA_BROKER_URL', 'localhost:29092')
TOPIC_NAME = f'topic_{CONNECTOR_NAME}'

WEBSOCKET_URL = "wss://stream.binance.com:9443/ws/btcusdt@trade"

VERBOSE = os.getenv('VERBOSE', 'true').lower() == 'true'


websocket.enableTrace(False)


def on_message(wsapp, message):
    global message_count

    payload = message.encode('utf-8') if isinstance(message, str) else message
    producer.send(TOPIC_NAME, value=payload)

    message_count += 1

    if VERBOSE and message_count % 1000 == 0:
        print(f"Message count: {message_count}", flush=True)

if __name__ == "__main__":
    message_count = 0

    producer = KafkaProducer(bootstrap_servers=KAFKA_BROKER_URL)
    
    wsapp = websocket.WebSocketApp(WEBSOCKET_URL, on_message=on_message)
    wsapp.run_forever()
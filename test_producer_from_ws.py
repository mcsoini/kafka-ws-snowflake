
# 
# 
# 

from kafka import KafkaConsumer, KafkaProducer
import websocket
import json
import os
from dotenv import load_dotenv

load_dotenv()

CONNECTOR_NAME = os.getenv('CONNECTOR_NAME')
TOPIC_NAME = f'topic_{CONNECTOR_NAME}'

producer = KafkaProducer(bootstrap_servers='localhost:9092')
consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    auto_offset_reset='earliest',
)

websocket.enableTrace(True)

def on_message(wsapp, message):
    
    print(f"-------------------------------- {TOPIC_NAME}")
    print(type(message))
    print(json.loads(message))

    # WebSocket `message` is already JSON text; do not json.dumps() it (that wraps it in a JSON string).
    payload = message.encode('utf-8') if isinstance(message, str) else message
    producer.send(TOPIC_NAME, value=payload)
    producer.flush()

wsapp = websocket.WebSocketApp("wss://stream.binance.com:9443/ws/btcusdt@kline_1s", on_message=on_message)

wsapp.run_forever()

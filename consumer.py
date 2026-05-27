from kafka import KafkaConsumer
from app import analyze_security
import json

consumer = KafkaConsumer(
    'security_events',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda m:
    json.loads(m.decode('utf-8'))
)

for message in consumer:

    data=message.value

    print("Received:",data)

    analyze_security.delay(data)
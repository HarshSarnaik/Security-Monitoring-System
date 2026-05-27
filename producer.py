from kafka import KafkaProducer
import json
import random
import time

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda x:
    json.dumps(x).encode('utf-8')
)

topic="security_events"

while True:

    sensors=[

        {
            "sensor":"motion",
            "value":random.randint(0,100)
        },

        {
            "sensor":"temperature",
            "value":random.randint(20,80)
        },

        {
            "sensor":"door",
            "value":random.choice(
                ["open","closed","forced"]
            )
        },

        {
            "sensor":"smoke",
            "value":random.randint(0,100)
        },

        {
            "sensor":"camera",
            "value":random.choice(
                ["known","unknown_person"]
            )
        }

    ]

    event=random.choice(sensors)

    producer.send(topic,event)

    print("Sent:",event)

    time.sleep(2)
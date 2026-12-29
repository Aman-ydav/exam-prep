# Kafka PRODUCER: sends student records to the topic "students"   (pip install kafka-python)
import json
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda record: json.dumps(record).encode("utf-8"),    # dictionary -> bytes
)
students = [{"id": 101, "name": "Rahul", "marks": 85}, {"id": 102, "name": "Priya", "marks": 92}, {"id": 103, "name": "Amit", "marks": 76}]
for s in students:
    producer.send("students", s)
    print("sent", s)
producer.flush()          # wait until everything is really sent
producer.close()

# Kafka CONSUMER: reads student records from the topic "students"   (pip install kafka-python)
import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "students",
    bootstrap_servers="localhost:9092",
    group_id="student-readers",                  # consumers in one group share the work
    auto_offset_reset="earliest",                # a new group starts from the beginning
    value_deserializer=lambda data: json.loads(data.decode("utf-8")),    # bytes -> dictionary
)
for message in consumer:                         # waits for messages; press Ctrl+C to stop
    print("partition", message.partition, "offset", message.offset, "->", message.value)

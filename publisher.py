import paho.mqtt.client as mqtt
import json
import time
import random

client = mqtt.Client()
client.connect("broker.hivemq.com", 1883)

while True:

    room1 = {
        "temperature": random.randint(20,30),
        "humidity": random.randint(40,60)
    }

    room2 = {
        "temperature": random.randint(25,35),
        "humidity": random.randint(50,80)
    }

    camera = {
        "person_count": random.randint(0,10),
        "emotion": "happy"
    }

    client.publish("home/room1", json.dumps(room1))
    client.publish("home/room2", json.dumps(room2))
    client.publish("camera/analytics", json.dumps(camera))

    print("Published all nodes")

    time.sleep(2)
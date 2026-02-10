import json
import paho.mqtt.client as mqtt
import time

def on_message(client, userdata, msg):
    result = json.loads(msg.payload.decode())
    print("\n🎉 FINAL RESULT:")
    print(result)

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("final/result")

citizen_data = {
    "age": 22,
    "income": 250000,
    "category": "student"
}

time.sleep(1)
client.publish("citizen/input", json.dumps(citizen_data))
print("📤 Citizen data sent")

client.loop_forever()

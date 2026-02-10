import json
import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    client.publish("policy/output", json.dumps(data))
    print("📜 Policy processed and forwarded")

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("citizen/input")

print("📜 Policy Agent running...")
client.loop_forever()

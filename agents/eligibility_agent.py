import json
import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    client.publish("eligibility/output", json.dumps(data))
    print("✅ Forwarded data to Benefit Agent")

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("policy/output")

print("✅ Eligibility Agent running...")
client.loop_forever()


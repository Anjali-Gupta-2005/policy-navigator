import json
import paho.mqtt.client as mqtt

with open("../data/schemes.json") as f:
    schemes = json.load(f)

def on_message(client, userdata, msg):
    citizen = json.loads(msg.payload.decode())
    eligible = []

    for scheme in schemes:
        if citizen["age"] <= scheme["age_max"] and \
           citizen["income"] <= scheme["income_max"] and \
           citizen["category"] == scheme["category"]:
            eligible.append(scheme)

    client.publish("final/result", json.dumps(eligible))
    print("🎁 Processed eligibility and sent result")

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("eligibility/output")

print("🎁 Benefit Agent running...")
client.loop_forever()

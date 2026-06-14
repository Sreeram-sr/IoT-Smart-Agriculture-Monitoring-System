import paho.mqtt.client as mqtt
import requests
import json

# --- Configuration ---
MQTT_BROKER = "broker.hivemq.com"
MQTT_TOPIC = "mytopic/agriculture/sensors"
THINGSPEAK_API_KEY = "AVOCLBF7U5DVHJKM"


def on_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT Broker with result code {rc}")
    client.subscribe(MQTT_TOPIC)
    print(f"Subscribed to topic: {MQTT_TOPIC}")


def on_message(client, userdata, msg):
    payload_str = msg.payload.decode("utf-8")
    print(f"\n[MQTT Received] Raw Message: {payload_str}")

    try:
        data = json.loads(payload_str)
        t = data.get("temp")
        h = data.get("hum")
        s = data.get("soil")

        thingspeak_url = f"https://api.thingspeak.com/update?api_key={THINGSPEAK_API_KEY}&field1={t}&field2={h}&field3={s}"

        response = requests.get(thingspeak_url)
        if response.text != "0":
            print(f"[ThingSpeak] Successfully updated! Entry ID: {response.text}")
        else:
            print("[ThingSpeak] Update failed (Throttled or incorrect API key).")

    except Exception as e:
        print(f"Error parsing data: {e}")


client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("Connecting to broker...")
client.connect(MQTT_BROKER, 1883, 60)
client.loop_forever()
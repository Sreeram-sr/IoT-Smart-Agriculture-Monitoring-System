import paho.mqtt.client as mqtt
import json
import time
import random

MQTT_BROKER = "broker.hivemq.com"
MQTT_TOPIC = "mytopic/agriculture/sensors"

client = mqtt.Client()
client.connect(MQTT_BROKER, 1883, 60)

print("Automated publisher started... Press Ctrl+C to stop.")

try:
    while True:
        # Generate slightly drifting values to simulate realistic environment fluctuations
        simulated_data = {
            "temp": round(random.uniform(23.0, 29.0), 1),
            "hum": round(random.uniform(55.0, 65.0), 1),
            "soil": round(random.uniform(410.0, 490.0), 1)
        }

        payload = json.dumps(simulated_data)
        client.publish(MQTT_TOPIC, payload)
        print(f"[Sent] {payload}")

        # Respect ThingSpeak's rate limit for free tier accounts
        time.sleep(20)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
    client.disconnect()
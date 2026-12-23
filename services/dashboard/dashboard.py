"""Dashboard stand-in: subscribes to a topic filter and prints every message it receives."""

import os
import time

import paho.mqtt.client as mqtt

BROKER_HOST = os.environ.get("BROKER_HOST", "broker")
BROKER_PORT = int(os.environ.get("BROKER_PORT", "1883"))
TOPIC_FILTER = os.environ.get("TOPIC_FILTER", "home/#")


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"dashboard connected ({reason_code}), subscribing to {TOPIC_FILTER}", flush=True)
    client.subscribe(TOPIC_FILTER, qos=0)


def on_message(client, userdata, msg):
    print(f"{msg.topic} {msg.payload.decode(errors='replace')}", flush=True)


def connect_with_retry(client: mqtt.Client) -> None:
    while True:
        try:
            client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
            return
        except OSError as exc:
            print(f"broker not ready ({exc}), retrying in 2s", flush=True)
            time.sleep(2)


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="dashboard")
    client.on_connect = on_connect
    client.on_message = on_message
    connect_with_retry(client)
    client.loop_forever()


if __name__ == "__main__":
    main()

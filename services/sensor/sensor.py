"""Fake temperature sensor: publishes a reading to MQTT at a fixed interval."""

import json
import os
import random
import time
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

BROKER_HOST = os.environ.get("BROKER_HOST", "broker")
BROKER_PORT = int(os.environ.get("BROKER_PORT", "1883"))
TOPIC = os.environ.get("TOPIC", "home/kitchen/temp")
INTERVAL_SECONDS = float(os.environ.get("INTERVAL_SECONDS", "2"))


def connect_with_retry(client: mqtt.Client) -> None:
    # The broker may not be accepting connections yet when this container starts.
    while True:
        try:
            client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
            return
        except OSError as exc:
            print(f"broker not ready ({exc}), retrying in 2s", flush=True)
            time.sleep(2)


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="sensor-kitchen")
    connect_with_retry(client)
    client.loop_start()
    print(f"sensor connected, publishing to {TOPIC} every {INTERVAL_SECONDS}s", flush=True)

    try:
        while True:
            payload = {
                "temp_c": round(random.uniform(19.0, 23.0), 2),
                "ts": datetime.now(timezone.utc).isoformat(),
            }
            client.publish(TOPIC, json.dumps(payload), qos=0)
            print(f"published {TOPIC} {payload}", flush=True)
            time.sleep(INTERVAL_SECONDS)
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()

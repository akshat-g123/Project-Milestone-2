from google.cloud import pubsub_v1
import glob
import json
import os
import random
import numpy as np
import time

# Find service account key in current folder
files = glob.glob("*.json")
if not files:
    raise FileNotFoundError("No service account .json key found in this folder.")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

project_id = "project-22d45b0d-1857-45b7-b34"
topic_name = "smartMeterReadings"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_name)
print("Publishing to:", topic_path)

DEVICE_PROFILES = {
    "boston": {'temp': (51.3, 17.7), 'humd': (77.4, 18.7), 'pres': (1.019, 0.091)},
    "denver": {'temp': (49.5, 19.3), 'humd': (33.0, 13.9), 'pres': (1.512, 0.341)},
    "losang": {'temp': (63.9, 11.7), 'humd': (62.8, 21.8), 'pres': (1.215, 0.201)},
}
profileNames = ["boston", "denver", "losang"]

record_id = 1

while True:
    profile_name = profileNames[random.randint(0, 2)]
    profile = DEVICE_PROFILES[profile_name]

    temp = max(0, float(np.random.normal(profile['temp'][0], profile['temp'][1])))
    humd = max(0, min(float(np.random.normal(profile['humd'][0], profile['humd'][1])), 100))
    pres = max(0, float(np.random.normal(profile['pres'][0], profile['pres'][1])))

    msg = {
        "ID": record_id,
        "time": int(time.time()),
        "profile_name": profile_name,
        "temperature": temp,
        "humidity": humd,
        "pressure": pres
    }
    record_id += 1

    # Randomly eliminate some measurements
    if random.randrange(0, 10) < 1:
        msg["temperature"] = None
    if random.randrange(0, 10) < 1:
        msg["humidity"] = None
    if random.randrange(0, 10) < 1:
        msg["pressure"] = None

    record_value = json.dumps(msg).encode("utf-8")

    try:
        publisher.publish(topic_path, record_value).result()
        print("Published:", msg)
    except Exception as e:
        print("Failed to publish:", e)

    time.sleep(0.5)

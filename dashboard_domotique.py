import streamlit as st
from google.cloud import pubsub_v1
import os
import json
import pandas as pd
from datetime import datetime, timezone

# Configuration Pub/Sub
project_id = "domotique-iot"
subscription_id = "domotique-subscriber"
service_account_key_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "cle.json")

subscriber = pubsub_v1.SubscriberClient.from_service_account_file(service_account_key_path)
subscription_path = subscriber.subscription_path(project_id, subscription_id)

# Interface
st.title("🌡️ Dashboard Domotique - Température & Humidité")
placeholder = st.empty()

# Stockage des données
data_points = []

# Lecture d'un nombre fixe de messages (ex: 10)
def get_messages(limit=10):
    response = subscriber.pull(subscription=subscription_path, max_messages=limit)
    messages = []
    for msg in response.received_messages:
        payload = json.loads(msg.message.data.decode("utf-8"))
        payload["timestamp"] = datetime.now(timezone.utc)
        messages.append(payload)
        subscriber.acknowledge(subscription=subscription_path, ack_ids=[msg.ack_id])
    return messages

# Rendu en live
while True:
    new_data = get_messages()
    if new_data:
        data_points.extend(new_data)
        df = pd.DataFrame(data_points)

        with placeholder.container():
            st.line_chart(df.set_index("timestamp")[["temperature", "humidity"]])

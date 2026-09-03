from google.cloud import pubsub_v1
import os
import json

# 🔧 Configuration
project_id = "domotique-iot"
subscription_id = "domotique-subscriber"  # à créer si pas encore fait
service_account_key_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "cle.json")

# Initialiser le client
subscriber = pubsub_v1.SubscriberClient.from_service_account_file(service_account_key_path)
subscription_path = subscriber.subscription_path(project_id, subscription_id)

# Fonction de traitement des messages
def callback(message):
    data = message.data.decode("utf-8")
    print("📥 Message reçu :", data)
    message.ack()  # confirmer la réception

# Lancer l’écoute
print("🔍 En attente de messages...")
subscriber.subscribe(subscription_path, callback=callback)

# Garder le script actif
import time
while True:
    time.sleep(60)

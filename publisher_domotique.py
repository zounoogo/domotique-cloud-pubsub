import json
import os
import time
import random
from google.cloud import pubsub_v1

# Configuration
project_id = "domotique-iot"
topic_id = "domotique-donnees"
# Chemin vers la cle du compte de service (par defaut ./cle.json, surchargeable via variable d'environnement)
service_account_key_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "cle.json")

# Initialiser le client Pub/Sub
publisher = pubsub_v1.PublisherClient.from_service_account_file(service_account_key_path)
topic_path = publisher.topic_path(project_id, topic_id)

# ♻️ Boucle d'envoi de données
while True:
    # 🔁 Génération de données simulées
    temperature = round(random.uniform(18, 30), 1)  
    humidity = round(random.uniform(40, 70), 1)     

    payload = json.dumps({
        "temperature": temperature,
        "humidity": humidity
    })

    # 📤 Envoi vers Pub/Sub
    publisher.publish(topic_path, data=payload.encode("utf-8"))
    print("✅ Données publiées :", payload)

    time.sleep(5)  # pause de 5 secondes

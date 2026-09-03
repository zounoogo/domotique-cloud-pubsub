# Projet : Simulation d'un système IoT sécurisé par cryptographie post-quantique (RSA simulée) et blockchain JSON

import json
import os
import time
from datetime import datetime
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

# --------- 1. Génération ou chargement des clés ----------
def generate_or_load_keys():
    if not os.path.exists("keys"):
        os.makedirs("keys")
    priv_path = "keys/private.pem"
    pub_path = "keys/public.pem"

    if os.path.exists(priv_path) and os.path.exists(pub_path):
        with open(priv_path, "rb") as f:
            private_key = RSA.import_key(f.read())
        with open(pub_path, "rb") as f:
            public_key = RSA.import_key(f.read())
    else:
        key = RSA.generate(2048)
        private_key = key
        public_key = key.publickey()
        with open(priv_path, "wb") as f:
            f.write(private_key.export_key())
        with open(pub_path, "wb") as f:
            f.write(public_key.export_key())

    return private_key, public_key

# --------- 2. Simuler des données IoT ----------
def simulate_sensor_data():
    return {
        "device_id": "esp32-sim-001",
        "temperature": round(20 + 5 * os.urandom(1)[0] / 255, 2),
        "heart_rate": int(60 + 40 * os.urandom(1)[0] / 255),
        "BOL": int(90 + 10 * os.urandom(1)[0] / 255),
        "timestamp": datetime.now().isoformat()
    }

# --------- 3. Signature des données ----------
def sign_data(data, private_key):
    message = json.dumps(data).encode()
    hashed = SHA256.new(message)
    signature = pkcs1_15.new(private_key).sign(hashed)
    return signature

# --------- 4. Vérification de la signature ----------
def verify_signature(data, signature, public_key):
    try:
        message = json.dumps(data).encode()
        hashed = SHA256.new(message)
        pkcs1_15.new(public_key).verify(hashed, signature)
        return True
    except (ValueError, TypeError):
        return False

# --------- 5. Ajout à la blockchain JSON ----------
def add_to_blockchain(data, signature, is_valid):
    block = {
        "data": data,
        "signature": signature.hex(),
        "valid": is_valid
    }

    chain = []
    if os.path.exists("blockchain.json"):
        with open("blockchain.json", "r") as f:
            chain = json.load(f)

    chain.append(block)
    with open("blockchain.json", "w") as f:
        json.dump(chain, f, indent=4)

# --------- 6. Mesures de performance ----------
def measure_and_log(data, private_key, public_key):
    start_sign = time.time()
    signature = sign_data(data, private_key)
    end_sign = time.time()

    start_ver = time.time()
    is_valid = verify_signature(data, signature, public_key)
    end_ver = time.time()

    print("\n-- Résultat de la simulation --")
    print(f"Temps de signature     : {(end_sign - start_sign)*1000:.2f} ms")
    print(f"Temps de vérification  : {(end_ver - start_ver)*1000:.2f} ms")
    print(f"Taille de la signature : {len(signature)} octets")
    print(f"Signature valide ?     : {is_valid}")

    return signature, is_valid

# --------- 7. Main ----------
if __name__ == "__main__":
    private_key, public_key = generate_or_load_keys()
    data = simulate_sensor_data()
    signature, valid = measure_and_log(data, private_key, public_key)
    add_to_blockchain(data, signature, valid)
    print("\nBloc ajouté à la blockchain JSON (blockchain.json)")

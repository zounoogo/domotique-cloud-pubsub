# Système de surveillance domotique avec Google Cloud IoT (données simulées)

Projet IoT — Protocole IoT (INPT, S2-P2).

Simulation d'un système domotique qui génère des données de capteurs (température,
humidité), les publie sur **Google Cloud Pub/Sub**, les consomme côté abonné et les
affiche dans un **dashboard Streamlit**. Un module complémentaire simule la
sécurisation des données par signature RSA et un journal de type « blockchain » JSON.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `publisher_domotique.py` | Génère des données simulées et les publie sur le topic Pub/Sub |
| `subscriber_domotique.py` | S'abonne à la souscription et affiche les messages reçus |
| `dashboard_domotique.py` | Dashboard temps réel (Streamlit) : courbes température / humidité |
| `blockchain_simulation.py` | Signature RSA + vérification + ajout à un journal `blockchain.json` |
| `cle.json.example` | Modèle de clé de compte de service Google Cloud (à copier vers `cle.json`) |
| `Présentation/` | Rapport et slides du projet |

## Prérequis

- Python 3.9+
- Un projet Google Cloud avec l'API Pub/Sub activée
- Un topic `domotique-donnees` et une souscription `domotique-subscriber`
- Un compte de service avec les rôles Pub/Sub Publisher / Subscriber

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

## Configuration des identifiants

La clé du compte de service **n'est pas** versionnée (voir `.gitignore`).

1. Copier le modèle : `cp cle.json.example cle.json`
2. Y coller le contenu de votre clé de compte de service Google Cloud
3. (Optionnel) pointer vers un autre chemin :
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS=/chemin/vers/cle.json
   ```
   Par défaut les scripts lisent `./cle.json`.

## Utilisation

```bash
# Terminal 1 — publication des données simulées
python publisher_domotique.py

# Terminal 2 — lecture des messages
python subscriber_domotique.py

# Terminal 3 — dashboard temps réel
streamlit run dashboard_domotique.py

# Simulation cryptographie + blockchain JSON
python blockchain_simulation.py
```

## Sécurité

- Ne jamais commiter `cle.json`, le dossier `keys/` ou tout fichier `.pem`.
- Si une clé a déjà été exposée, la **révoquer** dans la console Google Cloud
  (IAM → Comptes de service → Clés) et en générer une nouvelle.

"""Tester le serveur MongoDB local, sans modifier la base."""
from pymongo import MongoClient
from pymongo.errors import PyMongoError

try:
    with MongoClient("mongodb://127.0.0.1:27017",
                     serverSelectionTimeoutMS=5000) as client:
        resultat = client.admin.command("ping")
        print("MongoDB répond au ping :", float(resultat["ok"]))
except PyMongoError as erreur:
    raise SystemExit(
        "MongoDB ne répond pas. Vérifier Docker Desktop et docker compose ps "
        "et le port 27017. Détail : " + str(erreur)
    ) from erreur

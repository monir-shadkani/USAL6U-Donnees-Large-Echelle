"""Importer une seule fois les deux collections du corpus pédagogique local."""
import json
from pathlib import Path
from pymongo import MongoClient
from pymongo.errors import PyMongoError

DOSSIER = Path(__file__).resolve().parent
URI = "mongodb://127.0.0.1:27017"
ATTENDUS = {"movies": 3000, "users": 1200}


def main():
    corpus = {}
    for nom, attendu in ATTENDUS.items():
        chemin = DOSSIER / f"movielens_{nom}.json"
        documents = json.loads(chemin.read_text(encoding="utf-8"))
        if not isinstance(documents, list) or len(documents) != attendu:
            raise ValueError(f"{chemin.name} : {attendu} documents attendus.")
        ids = [d["_id"] for d in documents]
        if len(set(ids)) != attendu:
            raise ValueError(f"{chemin.name} : identifiants en double.")
        corpus[nom] = documents

    with MongoClient(URI, serverSelectionTimeoutMS=5000) as client:
        client.admin.command("ping")
        db = client["MoviesLens"]
        # Contrôler les deux collections avant toute écriture.
        for nom in ATTENDUS:
            if db[nom].count_documents({}):
                raise SystemExit(
                    f"{nom} non vide : import annulé. "
                    "Si les données sont déjà présentes, ne pas réimporter."
                )
        for nom, documents in corpus.items():
            resultat = db[nom].insert_many(documents)
            print(nom, len(resultat.inserted_ids))
        print("Import terminé. Actualisez MoviesLens dans Compass.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, PyMongoError) as erreur:
        raise SystemExit(
            f"Import interrompu : {erreur}\n"
            "Vérifiez les fichiers et le conteneur MongoDB. Un import partiel ne doit "
            "pas être relancé sans vérifier les collections."
        ) from erreur

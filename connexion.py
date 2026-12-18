"""Premier essai : vérifier la connexion, sans modifier la base."""
from pprint import pprint
from pymongo import MongoClient

with MongoClient("mongodb://127.0.0.1:27017",
                 serverSelectionTimeoutMS=5000) as client:
    print("Ping :", client.admin.command("ping"))
    db = client["MoviesLens"]
    films, utilisateurs = db.movies, db.users
    print("Un extrait (films du genre Comédie) :")
    for film in films.find({"genres": "Comédie"},
                           {"_id": 0, "title": 1}).limit(3):
        pprint(film)

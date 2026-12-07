from import_donnees import get_hackernews
from classes.Corpus import Corpus
from classes.SearchEngine import SearchEngine
from fonctions import dicts

docs = []
coms = []

get_hackernews.requete_hacker_news("volcano", docs, coms)

id2doc, id2aut = dicts.docs_to_dict(docs)
corpus = Corpus("volcano", id2aut, id2doc)

moteur_recherche = SearchEngine(corpus)

requete = input("Entrez votre recherche svp : ")
resultats = moteur_recherche.search(requete, 5)

if len(resultats) == 0:
    print("Aucun document ne correspond à votre recherche !")
else:
    print(resultats)

import urllib.request
import urllib.parse
import xmltodict
import html
from classes.Document import *
from classes.Author import *
from datetime import datetime, timezone
from fonctions.dicts import *

def requete_arxiv(theme, docs, origines, auteurs):

    url_arxiv = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": "all:" + theme, "start": 0, "max_results": 50})
    print(url_arxiv)

    with urllib.request.urlopen(url_arxiv) as reponse:
        d_arxiv = xmltodict.parse(reponse.read())

    # print(d_arxiv.keys())                # feed : la racine du document XML
    # print(d_arxiv["feed"].keys())        # title, id, updated, entry...

    # Attention : s'il n'y a qu'un seul résultat, xmltodict renvoie un simple
    # dictionnaire et non une liste ; s'il n'y en a aucun, la clef entry est absente.
    entrees = d_arxiv["feed"].get("entry", [])
    if isinstance(entrees, dict):
        entrees = [entrees]
    # print(len(entrees))
    # print(entrees[0].keys())             # les champs disponibles pour un article
    # print("comment : ", entrees[1]["arxiv:comment"]) 
    # print(entrees[1]["author"]) 

    # Le champ contenant le contenu textuel est summary (le résumé de l'article).
    for entree in entrees:
        # texte = entree["summary"].replace("\n", " ").strip()

        # date = entree["published"]
        # date = datetime.fromisoformat(date.replace("Z", "+00:00"))

        auteur = entree["author"]

        # if "arxiv:comment" in entree.keys():
        #     comm = entree["arxiv:comment"]
        # else:
        #     comm = None

        # doc = ArxivDocument(titre = entree["title"], auteur = auteur, date = date,url = entree["link"], texte = texte, commentaires_auteurs= comm)
        doc = Document.creer_document(entree, source='arxiv')

        # Ajout permettant de gérer plusieurs auteurs, ils sont sous forme de liste de dictionnaires
        for aut in auteur:
            # print(aut)
            if isinstance(aut, dict):
                nom = aut["name"]
            if isinstance(aut, str): # Parfois ya une erreur. L'auteur est un simple string nommé name
                nom = aut

            auth = Author(name= nom)
            # print(auth.name)
            auteurs = aut_to_dict(auth, auteurs, doc)
        
        docs = doc_to_dict(doc, docs)
        origines.append("arxiv")
    
    # print(doc)
    return

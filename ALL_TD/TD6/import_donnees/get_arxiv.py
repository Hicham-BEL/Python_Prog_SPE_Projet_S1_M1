import html
import urllib.request
import urllib.parse
import xmltodict
import pandas as pd
from classes.Document import ArxivDocument
import math

def requete_arxiv(theme, docs):

    url_arxiv = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": "all:" + theme, "start": 0, "max_results": 1000})
    print(url_arxiv)

    with urllib.request.urlopen(url_arxiv) as reponse:
        d_arxiv = xmltodict.parse(reponse.read())

    print(d_arxiv.keys())                # feed : la racine du document XML
    print(d_arxiv["feed"].keys())        # title, id, updated, entry...
    print("Nb docs : ", d_arxiv["feed"].get("opensearch:totalResults"))


    nb_iterations = math.ceil(int(d_arxiv["feed"].get("opensearch:totalResults")) / 1000)
    print("Nb iterations : ", nb_iterations)

    for i in range(nb_iterations):
        
        start = int(i*1000)
        print("start : ",start)
        url_arxiv = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": "all:" + theme, "start": start, "max_results": 1000})

        with urllib.request.urlopen(url_arxiv) as reponse:
            d_arxiv = xmltodict.parse(reponse.read())

        # Attention : s'il n'y a qu'un seul résultat, xmltodict renvoie un simple
        # dictionnaire et non une liste ; s'il n'y en a aucun, la clef entry est absente.
        entrees = d_arxiv["feed"].get("entry", [])
        if isinstance(entrees, dict):
            entrees = [entrees]
        print(len(entrees))
        print(entrees[0].keys())             # les champs disponibles pour un article
        print(entrees[0]["id"])
        print(entrees[0]["link"])

        # Le champ contenant le contenu textuel est summary (le résumé de l'article).
        for entree in entrees:
            texte = entree["summary"].replace("\n", " ").strip()
            origines.append("arxiv")
            docs.append(ArxivDocument(entree["title"], entree["author"], [entree["published"], entree["updated"]], entree["id"], texte, entree.get('arxiv:comment')))
            

    print("Taille du corpus :", len(docs))

    return
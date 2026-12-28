import urllib.parse
import urllib.request
import json
import html
from datetime import datetime, timezone
from classes.Document import *
from classes.Author import *
from fonctions.dicts import *

def get_json(url):
    try:
        with urllib.request.urlopen(url) as reponse:
            d_hn = json.load(reponse)

    except Exception as e:
        print("Erreur récupération json : ", e)
        raise
    return d_hn

# Met dans des listes les stories et les commentaires
def hits_to_list(hits, docs, origines, auteurs): 

    for hit in hits: # Dans un hit se trouve toutes les données qui nous intéresse


        # texte = hit.get("story_text")
        # if not texte:
        #     texte = hit.get("title", "")
            
        # # Nettoyage des balises html dans le texte
        # texte = html.unescape(texte).replace("<p>", " ").strip()
        # dict_hit["texte"] = texte

        # date = hit.get("created_at")
        # date = datetime.fromisoformat(date.replace("Z", "+00:00"))
        # auteur = hit.get("author")

        # doc = HackerNewsDocument(titre = hit.get("title"), auteur = auteur, date = date, url = hit.get("url"), texte = texte, children= hit.get("children"))
        doc = Document.creer_document(entree= hit, source = 'hackernews')
        auth = Author(name=hit.get("author"))
        

        auteurs = aut_to_dict(auth, auteurs, doc)
        docs = doc_to_dict(doc, docs)
        origines.append("HackerNews")
            
    # print(doc)
    return

def requete_hacker_news(theme, docs, origines, auteurs): # Requête l'api, max 10000 requêtes / minutes

    nb_hits_page = 1000

    url = "https://hn.algolia.com/api/v1/search_by_date?" + urllib.parse.urlencode(
        {"query": theme, "tags": "(story)", "hitsPerPage": nb_hits_page}) # Ajout des commentaires dans les tags

    print("requete: ", url)

    d_hn = get_json(url)
    #print(d_hn)

    nb_hits = d_hn["nbHits"]
    print("Nombre de hits trouvés (story) : ", nb_hits)

    hits = d_hn["hits"]
    print("enregistrement des 1000 premiers hits")
    hits_to_list(hits, docs, origines, auteurs)
    print("Enregistrement terminé.")

    return
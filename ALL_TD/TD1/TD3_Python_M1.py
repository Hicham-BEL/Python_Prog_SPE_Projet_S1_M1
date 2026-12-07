import json as j
import urllib3
import urllib.request
import html
import xmltodict
import pandas as pd

#%%

#Pour le Json

def crea_url():
    theme = str(input("entrez le thème svp :"))
    url_debut = "https://hn.algolia.com/api/v1/search?query="
    url_fin = "&tags=story&hitsPerPage=50"
    return url_debut + theme + url_fin

    

with urllib.request.urlopen(crea_url()) as reponse:
    d_hn = j.load(reponse)
    
hits = d_hn['hits']

docs = []
for hit in hits:
    texte = hit.get("story_text")
    if not texte:
        texte = hit.get("title", "")
    texte = html.unescape(texte).replace("<p>", " ").strip()
    docs.append(texte)

#print(d_hn.keys())


print(docs)   

#%%

# Pour le XML

theme2 = "climate"

url_arxiv = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": "all:" + theme2, "start": 0, "max_results": 5})

print(url_arxiv)

with urllib.request.urlopen(url_arxiv) as reponse:
    d_arxiv = xmltodict.parse(reponse.read())

print(d_arxiv.keys())



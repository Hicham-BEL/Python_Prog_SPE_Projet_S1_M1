from api.get_hacker_news import *
from api.get_arxiv import *
import pandas as pd

theme = "surveillance"
id2doc = {}
origines = []
id2aut = {}

requete_hacker_news(theme, id2doc, origines, id2aut)
requete_arxiv(theme, id2doc, origines, id2aut)

# print(id2doc)
# print(id2aut)

for key in id2aut.keys():
    print(id2aut[key].taille_moyenne_doc())

# df = pd.DataFrame({"id": range(len(docs)),
#                    "texte": docs,
#                    "origine": origines})
# print(df.shape)
# print(df.head())
# print(df["origine"].value_counts())

# df.to_csv("corpus.csv", sep="\t", index=False)

# df = pd.read_csv("corpus.csv", sep="\t")
# print(df.shape)
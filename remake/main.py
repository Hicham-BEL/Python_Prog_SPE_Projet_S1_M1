from api.get_hacker_news import *
from api.get_arxiv import *
import pandas as pd
from classes.Corpus import *
from classes.SearchEngine import *

theme = "surveillance"
id2doc = {}
origines = []
id2aut = {}

requete_hacker_news(theme, id2doc, origines, id2aut)
requete_arxiv(theme, id2doc, origines, id2aut)

test = Corpus(nom = "Copus_test", dict_auteurs= id2aut, dict_docs= id2doc)
# test.afficher_par_date(3)
#test.afficher_par_titre(3)
# test.save("/home/User/Documents/Cours/M1/Python/github/Python_Prog_SPE_Projet_S1_M1/remake/test")

# test = Corpus(nom = "Copus_test", dict_auteurs= id2aut, dict_docs= id2doc)
# test.load("/home/User/Documents/Cours/M1/Python/github/Python_Prog_SPE_Projet_S1_M1/remake/test")
# test.afficher_par_titre(3)

# print(id2doc)
# print(id2aut)

# for key in id2aut.keys():
#     print(id2aut[key].taille_moyenne_doc())

# df = pd.DataFrame({"id": range(len(docs)),
#                    "texte": docs,
#                    "origine": origines})
# print(df.shape)
# print(df.head())
# print(df["origine"].value_counts())

# df.to_csv("corpus.csv", sep="\t", index=False)

# df = pd.read_csv("corpus.csv", sep="\t")
# print(df.shape)

# print(test.search("state"))

# res = test.concorde("state", 30)
# print(res)

# res2 = test.construire_freq()
# res3 = test.construire_vocabulaire()

# print(res2)
# print(res3)

moteur_recherche = SearchEngine(test)

requete = input("Entrez votre recherche svp : ")
resultats = moteur_recherche.search(requete, 5)

if len(resultats) == 0:
    print("Aucun document ne correspond à votre recherche !")
else:
    print(resultats)

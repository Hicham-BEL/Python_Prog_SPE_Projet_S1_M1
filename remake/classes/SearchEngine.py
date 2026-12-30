import re
import math
import numpy as np
import pandas as pd
from tqdm.auto import tqdm
from scipy.sparse import csr_matrix

class SearchEngine:
    def __init__(self, corpus):
        self.corpus = corpus
        self.vocab = self.corpus.construire_vocabulaire()
        self.mat_TF = self.construire_mat_TF()
        self.maj_vocab()
        self.mat_TF_IDF = self.construire_mat_TF_IDF()

    def construire_mat_TF(self):
        ligne = [] # liste indice des documents
        colonne = [] # liste des id (indice) des mots
        valeur = [] # liste du nb d'occurences de chaque mot (dans le doc)
    
        compteur_doc = 0 # compteur du nb de documents
        for doc in tqdm(self.corpus.id2doc.values(), desc= "Matrice TF", leave=True):
            texte = self.corpus.nettoyer_texte(doc.texte)
            mots = re.split(r"[\s\.,;:!?\"'()\[\]{}<>\-_/\\]+", texte)
    
            # Compter le nb d'occurences de chaque mot
            compteur_mots = {}
            for mot in mots:
                if mot != "":
                    if mot not in compteur_mots:
                        compteur_mots[mot] = 1
                    else:
                        compteur_mots[mot] += 1
    
            # Remplir la mat_TF avec les trois listes (ligne, colonne, valeur)
            for mot in compteur_mots:
                if mot in self.vocab:
                    id_mot = self.vocab[mot]["id"]
                    ligne.append(compteur_doc)
                    colonne.append(id_mot)
                    valeur.append(compteur_mots[mot])
    
            compteur_doc += 1
    
        # Dimensions de mat_TF pour le paramètre shape (nombre de documents x nombre de mots)
        nb_docs = len(self.corpus.id2doc)
        nb_mots = len(self.vocab)
    
        mat_TF = csr_matrix((valeur, (ligne, colonne)), shape=(nb_docs, nb_mots))
        return mat_TF

    # Mets à jour dans un dico vocab le nombre d'occurrences pour chaque mot et le nombre de documents contenant chaque mot à partir de la matrice mat_TF
    def maj_vocab(self):
        total_occurrences = self.mat_TF.sum(axis=0).A1 # Somme des occurrences pour chaque mot
        nb_documents = (self.mat_TF > 0).sum(axis=0).A1 # Nombre de documents contenant chaque mot

        # MAJ du dict vocab avec les nouvelles valeurs
        for mot in self.vocab:
            id_mot = self.vocab[mot]["id"]
            self.vocab[mot]["nb_occurrences"] = int(total_occurrences[id_mot])
            self.vocab[mot]["nb_documents"] = int(nb_documents[id_mot])

        # Idem que construire_mat_TF avec en plus le score TF-IDF de chaque mot dans chaque document
    def construire_mat_TF_IDF(self):
        ligne = []
        colonne = []
        valeur = []

        nb_docs = len(self.corpus.id2doc)
        nb_mots = len(self.vocab)

        compteur_doc = 0
        for doc in tqdm(self.corpus.id2doc.values(), desc= "matrice TF-IDF", leave=True):
            texte = self.corpus.nettoyer_texte(doc.texte)
            mots = re.split(r"[\s\.,;:!?\"'()\[\]{}<>\-_/\\]+", texte)

            compteur_mots = {}
            nb_mots_doc = 0
            for mot in mots:
                if mot != "":
                    nb_mots_doc += 1
                    if mot not in compteur_mots:
                        compteur_mots[mot] = 1
                    else:
                        compteur_mots[mot] += 1

            # Calculer le TF-IDF de chaque mot du document + remplir les même liste que construire_mat_TF classique
            for mot in compteur_mots:
                if mot in self.vocab and self.vocab[mot]["nb_documents"] > 0:
                    tf = compteur_mots[mot] / nb_mots_doc
                    idf = math.log10(nb_docs / self.vocab[mot]["nb_documents"])
                    score_tf_idf = tf * idf
                    id_mot = self.vocab[mot]["id"]
                    ligne.append(compteur_doc)
                    colonne.append(id_mot)
                    valeur.append(score_tf_idf)

            compteur_doc += 1

        mat_TF_IDF = csr_matrix((valeur, (ligne, colonne)), shape=(nb_docs, nb_mots))
        return mat_TF_IDF

    # Transforme la requete utilisateur en un vecteur (de la taille du dico vocab)
    def construire_vecteur_requete(self, requete):
        nb_mots = len(self.vocab)
        vecteur_requete = np.zeros(nb_mots) # vecteur de 0 avec 1 case / mot du dico vocab

        texte = self.corpus.nettoyer_texte(requete)
        mots = re.split(r"[\s\.,;:!?\"'()\[\]{}<>\-_/\\]+", texte)

        # Remplir le vecteur requete avec nb occurences de chaque mot dans vocab (dico)
        for mot in mots:
            if mot in self.vocab:
                id_mot = self.vocab[mot]["id"]
                vecteur_requete[id_mot] += 1
        
        return vecteur_requete

    # Recherche les meilleures doc correspondant à la requête grâce à la similarité du cosinus (comme un moteur de recherche classique)
    def search(self, requete, nb_resultats = 5):
        vecteur_requete = self.construire_vecteur_requete(requete)
        norme_requete = math.sqrt(np.sum(vecteur_requete ** 2)) # permet l'ajustement selon le nb de mots de la requete (ramène le score entre 1 et 0)

        # si aucun mot n'est dans vocab alors on arrete tout
        if norme_requete == 0:
            return pd.DataFrame()

        resultat = []

        for i, doc in tqdm(enumerate(self.corpus.id2doc.values()), leave=True, desc= "Search"):
            vecteur_doc = self.mat_TF_IDF[i].toarray()[0] # ligne du document sous la forme d'une liste simple
            norme_doc = math.sqrt(np.sum(vecteur_doc ** 2)) # longueur du doc (permet de mesurer la densité des mots sans avantager les doc les plus longs)

            if norme_doc > 0:
                produit_scalaire = np.dot(vecteur_requete, vecteur_doc) # mesure les mots en commun
                score = produit_scalaire / (norme_requete * norme_doc) # score de densité entre 0 et 1

                if score > 0:
                    resultat.append((round(score, 4), doc.titre, doc.auteur))
        # trier les resultats du plus grand score au plus petit
        resultat.sort(key=lambda x: x[0], reverse = True)
        resultat = pd.DataFrame(resultat[:nb_resultats], columns = ["score", "titre", "auteur"])

        return resultat
    

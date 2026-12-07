import re
import pandas as pd
import pickle

class Corpus:

    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, nom, dict_auteurs, dict_docs):
        if hasattr(self, "_initialise"): # Empêche d'initialiser deux fois le corpus. Les modifs peuvent se faire manuellement
            return
        self.nom = nom
        self.authors = dict_auteurs
        self.id2doc = dict_docs
        self.ndoc = int(len(dict_docs))
        self.naut = int(len(dict_auteurs))
        self._initialise = True
        self._texte_complet = None

    def afficher_par_date(self, nb_doc):
        docs_tries = sorted(self.id2doc.values(), key = lambda doc: doc.date)
        
        for doc in docs_tries[:nb_doc]:
            print(doc)
            
    def afficher_par_titre(self, nb_doc):
        docs_tries = sorted(self.id2doc.values(), key = lambda doc: doc.titre)
        
        for doc in docs_tries[:nb_doc]:
            print(doc)
            
    def __repr__(self):
        return f"Corpus {self.nom} : {self.ndoc} documents et {self.naut} auteurs"
    
    # Sauvegarde du corpus sur le pc
    def save(self, nom_fichier):
        with open(nom_fichier, "wb") as sav:
            pickle.dump(self, sav)
        print(f"Sauvegarde du corpus dans {nom_fichier}")
    
    # Chargement du corpus depuis le pc
    def load(self, chemin_fichier):
        with open(chemin_fichier, "rb") as sav:
            corpus_load = pickle.load(sav)
        
        self.nom = corpus_load.nom
        self.authors = corpus_load.authors
        self.id2doc = corpus_load.id2doc
        self.ndoc = corpus_load.ndoc
        self.naut = corpus_load.naut
        self._texte_complet = None

    def search(self, mot):
        if self._texte_complet is None:
            
            self._texte_complet = " ".join( # Join avec un espace tous les textes contenus dans les docs
                getattr(doc, "texte", "") for doc in self.id2doc.values()) # Pour chaque texte de document stocké dans le dictionnaire
        
        return re.findall(mot, self._texte_complet) # Rend les passages du mot


    def concorde(self, expression, taille_contexte=30):
        
        if self._texte_complet is None:
            self._texte_complet = " ".join(
                getattr(doc, "texte", "") for doc in self.id2doc.values()
            )
        
        motif = re.compile(
            r"(?P<gauche>.{0,%d})(?P<motif>%s)(?P<droite>.{0,%d})"
            % (taille_contexte, expression, taille_contexte)
        )
        
        resultats = []
        for m in motif.finditer(self._texte_complet):
            resultats.append({
                "contexte gauche": m.group("gauche"),
                "motif trouvé":   m.group("motif"),
                "contexte droit": m.group("droite"),
            })
        
        return pd.DataFrame(resultats)


    def supprimer_balises(self, texte):

        if texte is None:
            return ""
            
        return re.sub(r"<[^>]+>", " ", texte)

    def nettoyer_texte(self, texte):

        if texte is None:
            return ""

        texte = self.supprimer_balises(texte)
        texte = texte.lower()
        texte = texte.replace("\n", " ")
        return texte


    def construire_vocabulaire(self):
        vocab = set() # permet d'éléminer les doublons
        for doc in self.id2doc.values():
            texte = self.nettoyer_texte(doc.texte)
            mots = re.split(r"[\s\.,;:!?\"'()\[\]{}<>\-_/\\]+", texte)# split sur espace, tabulation, ponctuation# split sur espace, tabulation, ponctuation
            vocab.update(mot for mot in mots if mot)

        vocab_trie = sorted(vocab)
        dictionnaire = {}
        for i, mot in enumerate(vocab_trie):
            dictionnaire[mot] = {
                "id": i,
                "nb_occurrences": 0,
                "nb_documents": 0
            }
        
        self.vocab = dictionnaire
        return dictionnaire


    def construire_freq(self):
        freq = {}
        df   = {}
        
        for doc in self.id2doc.values():
            texte = self.nettoyer_texte(doc.texte)
            mots = re.split(r"[\s\.,;:!?\"'()\[\]{}<>\-_/\\]+", texte)
            
            mots_du_doc = set(mot for mot in mots if mot)
            
            for mot in mots:
                if mot:
                    freq[mot] = freq.get(mot, 0) + 1
            for mot in mots_du_doc:
                df[mot] = df.get(mot, 0) + 1
        
        data = [
            {"mot": mot, "tf": freq[mot], "df": df[mot]}
            for mot in freq
        ]
        df_table = pd.DataFrame(data)
        df_table = df_table.sort_values("tf", ascending=False).reset_index(drop=True)
        return df_table
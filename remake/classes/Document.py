class Document:
    def __init__(self, titre, auteur, date, url, texte, type = "Document"):
        self.titre = titre
        self.auteur = auteur
        self.date = date
        self.url = url
        self.texte = texte
        self.type = type


    def infos(self):
        print("Titre : ", self.titre)
        print("Auteur : ", self.auteur)
        print("date : ", self.date)
        print("url : ", self.url)
        print("texte : ", self.texte)

    def __str__(self):
        return f"Titre : {self.titre} - Date de publication : {self.date} - Type : {self.type}"


class HackerNewsDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, children, origine = "HackerNews"):
        super().__init__(titre, auteur, date, url, texte, type= origine)
        # Récupère le nombre de commentaires mais pas leur contenu
        self.nb_commentaires = len(children) if children is not None else 0
        self.origine = origine

    def get_nb_commentaires(self):
        return f"{self.titre} - Commentaires : {self.nb_commentaires}"
    
    def __str__(self):
        return f"{super().__str__()} - Commentaires : {self.nb_commentaires}"
    
    def getType(self):
        return self.type



class ArxivDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, commentaires_auteurs=None, origine = "Arxiv"):
        auteur = self.gestion_auteurs(auteur)
        super().__init__(titre, auteur, date, url, texte, type=origine)
        self.commentaires_auteurs = commentaires_auteurs
        self.origine = origine
        
    # Transforme la liste de dictionnaires des auteurs en simple liste
    @staticmethod
    def gestion_auteurs(auteurs):
        if isinstance(auteurs, list):
            lst = []
            for a in auteurs:
                if isinstance(a, dict) and "name" in a:
                    lst.append(a["name"])
                elif isinstance(a, str):
                    lst.append(a)
            return lst
        else:
            return auteurs
        
    def get_commentaires_auteurs(self):
        return self.commentaires_auteurs
    
    
    def __str__(self):
        if self.commentaires_auteurs is None:
            comm_auteurs = "Aucun commentaire"
        else:
            comm_auteurs = self.commentaires_auteurs
        return f"{super().__str__()} - Commentaires Auteurs : {comm_auteurs}"
    
    def getType(self):
        return self.type

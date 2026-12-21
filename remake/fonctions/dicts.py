def doc_to_dict(doc, dico):

    if doc not in dico.keys():
        dico[len(dico)] = doc
    
    return dico


def aut_to_dict(auth, dico, doc):

    #print(auth.name)
    if auth.name not in dico.keys():
        auth.add(doc)
        dico[auth.name] = auth
    else:
        auth.add(doc)
        dico[auth.name] = auth

    return dico
import pickle
import time

class Code:
    crypte:str
    decalage:int

def constructeurCode(crypte:str,decalage:int):
    DonneeChiffree:Code
    DonneeChiffree=Code()
    DonneeChiffree.crypte=crypte
    DonneeChiffree.decalage=decalage
    return DonneeChiffree

def sauvegarder_donnees(crypte:str,decalage:int):
    try :
        fichier=open("Portefeuille.bin",'ab')

    except FileNotFoundError:
        fichier=open("Portefeuille.bin",'wb')
    mot:Code=constructeurCode(crypte,decalage)
    pickle.dump(mot,fichier)
    fichier.close()
    return

def lire_donnees()->list[Code]:
    liste:list[Code]
    liste=[]
    try:
        fichier=open("Portefeuille.bin",'rb')
    except FileNotFoundError:
        print("Erreur, le fichier Portefeuille.bin n'a pas été trouvé")
        return liste
    fini:bool=False
    while not fini:
        try:
            mot:Code=pickle.load(fichier)
            liste.append(mot)
        except EOFError:
            fini=True
    return liste

def dictionnaire() -> dict[str,int]: 
    dico:dict[str,int]
    dico={}
    liste=lire_donnees()
    for elem in liste:
        if elem.crypte not in dico:
            dico[elem.crypte]=elem.decalage
    return dico

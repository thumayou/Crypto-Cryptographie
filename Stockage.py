import pickle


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

def lire_donnees():
    try:
        fichier=open("Portefeuille.bin",'rb')
    except FileNotFoundError:
        print("Erreur, le fichier Portefeuille.bin n'a pas été trouvé")
        return
    fini:bool=False
    while not fini:
        try:
            mot:Code=pickle.load(fichier)
            print(mot.crypte,mot.decalage,sep=' : ')
        except EOFError:
            fini=True
    return 

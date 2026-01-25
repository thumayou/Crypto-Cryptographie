from CodeDecode import *
from tkinter import messagebox
from tkinter import *
import Stockage
def quitter():
     quit()
     return

def afficheCrypte():
    try :
        VariableDecalage=int(Decalage.get())
    except:
        messagebox.showerror("Erreur", "Veuillez choisir un nombre entre 0 et 55000")
        crypte.set('')
        return
    
    if VariableDecalage <0 or VariableDecalage>55000:
        messagebox.showerror("Erreur", "Veuillez choisir un nombre entre 0 et 55000")
        crypte.set('')
        return
    
    try :
        temp=encode(clair.get(), int(Decalage.get()))
    except:
        messagebox.showerror("Erreur", "Veuillez choisir un nombre entre 0 et 55000")
        crypte.set('')
        return
        
    crypte.set(temp)
    return

def afficheDecode():
    clair.set(decode(crypte.get(), int(Decalage.get())))
    return

def sauvegarder():
    Stockage.sauvegarder_donnees(crypte.get(),int(Decalage.get()))
    return

def afficherPortefeuille():
    #FenetrePortefeuille
    FenetreP=Tk()
    FenetreP.title('Portefeuille')
    FenetreP['bg']='black'
    #Definition des variables
    dico:dict[str,int]=Stockage.dictionnaire()
    listecles:list[str]=list(dico.keys())
    #lignes de la grille
    for i in range(0,len(dico)):
        labelLigne=Label(FenetreP,text=dico[listecles[i]],bg='black',fg='white')
        BtnDecoderLigne=Button(FenetreP,text='decoder',command=afficheDecode,bg='gray13',fg='white')
        entryLigne=Entry(FenetreP,textvariable=clair,bg='gray13',fg='white')
        labelLigne.grid(row=i,column=1)
        BtnDecoderLigne.grid(row=i,column=2)
        entryLigne.grid(row=i,column=3)
    FenetreP.mainloop()
    return

if __name__=="__main__":
    #FenêtrePrincipale
    Fenetre = Tk()
    Fenetre.title('Cryptographie')
    Fenetre['bg'] = 'black'
    #Definition des variables
    clair = StringVar()
    crypte = StringVar()
    Decalage = StringVar()
    #Labels
    nom = Label(Fenetre, text = 'Clair :',bg='black',fg='white')
    pnom = Label(Fenetre, text = 'Crypté :',bg='black',fg='white')
    LBLDecal = Label(Fenetre, text='Décalage:',bg='black',fg='white')
    #Entries
    textecrypte = Entry(Fenetre, width=50, textvariable=crypte,bg='gray13',fg='white')
    texteclair = Entry(Fenetre, width=50, textvariable=clair,bg='gray13',fg='white')
    EntDecal = Entry(Fenetre, width=50, textvariable=Decalage,bg='gray13',fg='white')
    #Buttons
    BtnPortefeuille = Button(Fenetre, text='Afficher Portefeuille',command=afficherPortefeuille,bg='gray13',fg='white')
    BtnCoder = Button(Fenetre, text =' Coder', command=afficheCrypte,bg='gray13',fg='white')
    BtnDecoder = Button(Fenetre, text =' Decoder', command=afficheDecode,bg='gray13',fg='white')
    Btnquitter = Button(Fenetre, text =' quitter', command=quitter,bg='gray13',fg='white')
    BtnSauver = Button(Fenetre, text=' Sauvegarder ', command=sauvegarder,bg='gray13',fg='white')
    #Grille

    nom.grid(row=0, column=1)
    pnom.grid(row=1, column=1)
    texteclair.grid(row=0, column=2)
    textecrypte.grid(row=1, column=2)
    Btnquitter.grid(row=0, column=0)
    BtnCoder.grid(row=0, column=3)
    BtnDecoder.grid(row=1, column=3)
    EntDecal.grid(row=2, column=2)
    LBLDecal.grid(row=2, column=1)
    BtnSauver.grid(row=2,column=3)
    BtnPortefeuille.grid(row=3,column=2)

    Fenetre.mainloop()
    

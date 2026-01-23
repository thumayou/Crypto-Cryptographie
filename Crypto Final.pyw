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


if __name__=="__main__":
    #Fenêtre
    Fenetre = Tk()
    Fenetre.title('Cryptographie')
    #Definition des variables
    clair = StringVar()
    crypte = StringVar()
    Decalage = StringVar()
    #Labels
    nom = Label(Fenetre, text = 'Clair :')
    pnom = Label(Fenetre, text = 'Crypté :')
    LBLDecal = Label(Fenetre, text='Décalage:')
    #Entries
    textecrypte = Entry(Fenetre, width=50, textvariable=crypte)
    texteclair = Entry(Fenetre, width=50, textvariable=clair)
    EntDecal = Entry(Fenetre, width=50, textvariable=Decalage)
    #Buttons
    BtnCoder = Button(Fenetre, text =' Coder', command=afficheCrypte)
    BtnDecoder = Button(Fenetre, text =' Decoder', command=afficheDecode)
    Btnquitter = Button(Fenetre, text =' quitter', command=quitter)
    BtnSauver = Button(Fenetre, text=' Sauvegarder ', command=sauvegarder)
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

    Fenetre.mainloop()

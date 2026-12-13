# 1ere fonction: mots en anglais 


def read_words(nom_fichier):
    liste_mots = []

    fichier = open(nom_fichier, "r") 

    for ligne in fichier:
        mot = ligne.strip()

        if len(mot) >= 3:
            mot = mot.upper()
            liste_mots.append(mot)

    fichier.close()

    return liste_mots


# 2eme fonction : les proteines 

def read_sequences(nom_fichier):
    dico = {}
    code = ""

    fichier = open(nom_fichier, "r")

    for ligne in fichier:
        ligne = ligne.strip()

        if ligne.startswith(">"):
            morceaux = ligne.split("|")
            code = morceaux[1]
            dico[code] = ""
        else:
            dico[code] = dico[code] + ligne

    fichier.close()

    return dico
#3eme fonction : mots dans les proteines

def search_words_in_proteome(liste_mots, dico_sequences):
    resultats = {}

    for mot in liste_mots:
        compteur = 0

        for code in dico_sequences:
            sequence = dico_sequences[code]
            #etape 5 
            #compteur = compteur + sequence.count(mot)
            if mot in sequence:
                compteur = compteur + 1

        if compteur > 0:
            print(mot, "found in", compteur, "sequences")
            #etape 5 
            # print(mot, "found", compteur, "times")
        resultats[mot] = compteur

    return resultats

#4eme fonction : mot plus fréquent et pourcentage

def find_most_frequent_word(resultats):
    mot_max = ""
    nombre_max = 0

    for mot in resultats:
        if resultats[mot] > nombre_max:
            nombre_max = resultats[mot]
            mot_max = mot

    print("=>", mot_max, "found in", nombre_max, "sequences")

    return mot_max, nombre_max

#5eme fonction : calcul avec occurrence 






# main 

#f1

mots = read_words("english-common-words.txt")
print("Nombre de mots sélectionnés :", len(mots))
#f2
   
sequences = read_sequences("human-proteome.fasta")    
print("Nombre de séquences lues :", len(sequences))
print("Séquence de O95139 :", sequences["O95139"])
"""
compteur = 0
for code in sequences:
    print(code, ":", sequences[code])
    compteur = compteur + 1
    if compteur == 5:
        break"""
#f3
        
resultats = search_words_in_proteome(mots, sequences)        

#f4

mot_max, nombre_max = find_most_frequent_word(resultats)

pourcentage = nombre_max / len(sequences) * 100
print("Pourcentage :", round(pourcentage, 2), "%")

#etape 6 


from tkinter import *
from tkinter import messagebox

mots = []
sequences = {}
resultats = {}


def charger_mots():
    global mots
    mots = read_words("english-common-words.txt")
    messagebox.showinfo("Mots", str(len(mots)) + " mots chargés")


def charger_proteines():
    global sequences
    sequences = read_sequences("human-proteome.fasta")
    messagebox.showinfo("Protéines", str(len(sequences)) + " protéines chargées")


def afficher_sequence():
    code = entry_code.get().upper()
    if code in sequences:
        zone_texte.delete("1.0", END)
        zone_texte.insert(END, sequences[code])
    else:
        messagebox.showinfo("Erreur", "Code introuvable")


def lancer_recherche():
    global resultats
    resultats = search_words_in_proteome(mots, sequences)
    zone_texte.delete("1.0", END)
    for mot in resultats:
        if resultats[mot] > 0:
            zone_texte.insert(END, mot + " found " + str(resultats[mot]) + " times\n")


def mot_plus_frequent():
    mot_max, nombre_max = find_most_frequent_word(resultats)
    messagebox.showinfo("Mot le plus fréquent", mot_max + " found " + str(nombre_max) + " times")


fenetre = Tk()
fenetre.title("Mots anglais dans le protéome humain")

Button(fenetre, text="Charger les mots", command=charger_mots).pack()
Button(fenetre, text="Charger les protéines", command=charger_proteines).pack()

Label(fenetre, text="Code de la protéine :").pack()
entry_code = Entry(fenetre, bd=5)
entry_code.pack()
Button(fenetre, text="Afficher", command=afficher_sequence).pack()

Button(fenetre, text="Lancer la recherche", command=lancer_recherche).pack()
Button(fenetre, text="Mot le plus fréquent", command=mot_plus_frequent).pack()

zone_texte = Text(fenetre, width=80, height=20)
zone_texte.pack()

fenetre.mainloop()
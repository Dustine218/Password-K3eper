import random
import string
import time

try:
    import tkinter as tk
    from tkinter import messagebox
    TK_AVAILABLE = True
except ImportError:
    TK_AVAILABLE = False



def profil(): # Création du compte utilisateur (mail + mdp + phrase secrète)

    mail_compte = input("Entrez votre adresse mail: ")
    mdp_compte = input("Entrez votre mot de passe: ")
    phrase_securité_ = input("Entrez une phrase qui vous servira de connexion à chaque lancement du programme (ne l'oubliez pas 😉): ")

    def verification(): # Verif si c'est le bon mail, mdp et phrase secrète (3vie + essaye tout les X delay *2)
        mail_verif = input("Entrez votre adresse mail: ")
        mdp_verif = input("Entrez votre mot de passe: ")
        if mail_verif == mail_compte and mdp_verif == mdp_compte:
            print("Connexion réussie 1/2 ✅")
        else:
            print("Adresse mail ou mot de passe incorrect ❌")
        return

def verification():

    vie = 0
    delai = 3
    x = input("Entrez votre phrase secrète: ")
    while x != phrase_securité and vie < 3:
        print("Phrase secrète incorrecte ❌")
        vie += 1
        x = input("Entrez à nouveau votre phrase secrète: ")
    if x == phrase_securité:
        print("Bienvenue dans votre profil 👋")
    else:
        print("Vous avez essayé trop de fois. Merci de réessayer plus tard.")
        print(f"Attendez {delai} secondes avant de réessayer.")
        time.sleep(delai)
        delai *= 2*60   # Voir cmb de temps attendre


def creation_compte(): # Creation d'un module (met son identifiant + site + mdp soit auto soit perso) et on conserver

    identifiant = input("Entrez votre identifiant: ")
    plateforme = input("Entrez le site ou l'application: ")
    mdp = mot_de_passe()
    base_donnees.append((identifiant, plateforme, mdp))
    print("Voici vos informations : ", identifiant, plateforme, mdp)

    reponse = input("Voulez-vous changer vos informations? oui / non: ") #demande s'il veut changer ses infos 
    if reponse.lower() == "oui" or reponse.lower() == "Oui":    
        print("Veuillez changer vos informations:")
        new_identifiant = input("Entrez votre nouvel identifiant: ")
        new_plateforme = input("Entrez le nouveau site ou l'app: ")
        new_mdp = mot_de_passe() or input("Entrez votre nouveau mot de passe: ")
        print("Nouvelles informations : ", new_identifiant, new_plateforme, new_mdp)
    elif reponse.lower() == "non" or reponse.lower() == "Non":
        print("Vos informations ont été enregistrées avec succès.")


def barre_de_recherche():

    user = input("Entrez la plateforme ou l'identifiant que vous voulez voir ? ")
    trouve = False
    for compte in base_donnees:
        if user == compte[0] or user == compte[1]:
            print("Voici les informations trouvées : ", compte)     #faire afficher toutes les reponse
            trouve = True
    if not trouve:  
        print("Aucun mot de compte trouvé.")  # mettre en text 



def mot_de_passe(longueur=12):
  
    mot_de_passe = ""
    for _ in range(longueur):
        type_char = random.randint(0, 3)

        if type_char == 0:  # majuscule
            mot_de_passe += chr(random.randint(65, 90))
        elif type_char == 1:  # minuscule
            mot_de_passe += chr(random.randint(97, 122))
        elif type_char == 2:  # chiffre
            mot_de_passe += chr(random.randint(48, 57))
        else:  # symbole
            mot_de_passe += chr(random.randint(33, 47))

    return mot_de_passe



def generate_username(prenoms, longueur_chiffres=2):
    
    prenom = random.choice(prenoms).lower()
    chiffres = "".join(str(random.randint(0, 9)) for _ in range(longueur_chiffres))
    return prenom + chiffres






phrase_securité = None
base_donnees = []


def print_start_text():
    print("\n" + "=" * 40)
    print("   BIENVENUE DANS PASSWORD-K3EPER")
    print("   Le programme démarre...")
    print("=" * 40 + "\n")


def show_start_popup():
    if TK_AVAILABLE:
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("Password-K3eper", "Bienvenue !\nLe programme démarre.")
        root.destroy()
    else:
        print_start_text()


def main():
    show_start_popup()
    global phrase_securité, base_donnees
    phrase_securité = input("Entrez une phrase qui vous servira de connexion à chaque lancement du programme (ne l'oubliez pas 😉): ")
    base_donnees = []


if __name__ == "__main__":
    main()

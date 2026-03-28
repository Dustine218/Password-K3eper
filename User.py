import random
from datetime import datetime
import os


def generate_username(prenoms, longueur_chiffres=2):
    
    prenom = random.choice(prenoms).lower()
    chiffres = "".join(str(random.randint(0, 9)) for _ in range(longueur_chiffres))
    return prenom + chiffres


def generate_password(longueur=12):
  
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



liste_prenoms = [
    "Lucas", "Nathan", "Leo", "Hugo", "Gabriel", "Arthur", "Louis", "Raphael", "Ethan", "Noah",
    "Mathis", "Tom", "Axel", "Clément", "Maxime", "Théo", "Antoine", "Paul", "Julien", "Alexandre",
    "Benjamin", "Léo", "Romain", "Nicolas", "Enzo", "Victor", "Simon", "Jules", "Eliott", "Malo",
    "Thomas", "Florian", "Matthieu", "David", "Kevin", "Cédric", "Robin", "Maxence", "Yann", "Dylan",
    "Samuel", "Lucas", "Gabriel", "Liam", "Marius", "Vincent", "Baptiste", "Clément", "Quentin", "Alexis",
    "Adrien", "Oscar", "Sacha", "Nathaniel", "Evan", "Mathéo", "Loïc", "Damien", "Ruben", "Benjamin",
    "Thibault", "Louis", "Hadrien", "Gabin", "Eliot", "Nohan", "César", "Timéo", "Amaury", "Julian",
    "Lenny", "Matis", "Noé", "Sullivan", "Matéo", "Marin", "Corentin", "Elias", "Aymeric", "Loris",
    "Kylian", "Johan", "Samuel", "Antony", "Robin", "Malo", "Tristan", "Maximilien", "Alban", "Florian",
    "Esteban", "Basile", "Raphaël", "Théodore", "Rayan", "Ewen", "Gaspard", "Elouan", "Naël", "Timothée",

    "Emma", "Chloé", "Léa", "Manon", "Inès", "Camille", "Sarah", "Louise", "Jade", "Zoé",
    "Anna", "Lucie", "Clara", "Eva", "Alice", "Lola", "Mia", "Mathilde", "Rose", "Léna",
    "Émilie", "Charlotte", "Julia", "Margaux", "Romane", "Laura", "Marine", "Pauline", "Océane", "Ambre",
    "Elise", "Adèle", "Sofia", "Lina", "Victoria", "Maëlys", "Amélie", "Noémie", "Aurélie", "Alicia",
    "Anaïs", "Gabrielle", "Victoria", "Louna", "Clémence", "Mélanie", "Julie", "Sophie", "Amandine", "Caroline",
    "Axelle", "Éléonore", "Jeanne", "Nina", "Célia", "Anaëlle", "Margot", "Fanny", "Éva", "Élisa",
    "Maëlle", "Justine", "Catherine", "Amira", "Léonie", "Salomé", "Océanne", "Angèle", "Élodie", "Violette",
    "Alix", "Daphné", "Auriane", "Inaya", "Émeline", "Noa", "Aurore", "Amandine", "Morgane", "Léana",
    "Tessa", "Elina", "Capucine", "Isabelle", "Alessia", "Héloïse", "Naomi", "Cassandra", "Clara", "Lilou",
    "Élina", "Solène", "Nora", "Amaya", "Yasmine", "Anastasia", "Mila", "Anouk", "Élise", "Camélia"
]

# Chemin
folder_path = "USER"

# SAVE dans un .txt + rajout chaque fois ex script
def save_to_file(username, password):
    os.makedirs(folder_path, exist_ok=True)
    file_path = os.path.join(folder_path, "account_log.txt")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"[{now}] USERNAME: {username} | PASSWORD: {password}\n")

    print(f"OK Identifiants enregistrés dans {file_path}")


username = generate_username(liste_prenoms, longueur_chiffres=2)
password = generate_password(16)

print("Username :", username)
print("Password :", password)

save_to_file(username, password)
# Password-K3eper

# 28/03
    vérif backend
    commencer front

# 03/04
    commencer node.js pour electron
    

# GOAL: 20/04
    -finir interface
    -Voir si bien mettre mdp github ou voir si save local ou héberger
    -Bien faire sécurité 
            -Connexion du début (phrase/patern)
            -No share/ bug
            Different compte, aucun mdp partagé entre
    Donner accés à certains

# Electron

Un prototype Electron est disponible dans le dossier `electron-app`.

Pour lancer l’interface Electron :
1. Ouvre un terminal dans `electron-app`
2. Exécute `npm install`
3. Ensuite `npm start`

Cette app représente le front hors Python. Plus tard, on pourra connecter Electron à ton backend Python via une API locale ou un fichier de données.



# Have Been pwned PAGE
    Tu peux afficher un autre site dans ton site avec un <iframe> si le site accepte d’être affiché dans une iframe.

    Exemple :
            <iframe src="https://exemple.com" width="100%" height="800"></iframe>
            
    Important :
    si le site met X-Frame-Options: DENY ou sameorigin, tu ne peux pas l’afficher.
    tu peux interagir avec le site dans l’iframe (clics, scroll), mais tu ne peux pas accéder à son contenu JS/DOM si ce n’est pas le même domaine (sécurité navigateur).
    si tu veux communiquer entre ton site et l’iframe, il faut utiliser window.postMessage() et le site externe doit aussi accepter ces messages.
    Dans Electron, tu peux aussi utiliser un webview, mais c’est la même idée : ce n’est pas possible de “prendre” une interface externe et la manipuler librement si le site n’est pas à toi.

    Donc :
        si le site autorise l’iframe → tu peux l’afficher.
        si le site est externe et bloque l’iframe → tu ne peux pas l’intégrer directement.
        si tu veux vraiment “faire comme si c’était ton site”, il faut une API ou un proxy côté serveur, pas juste du HTML.

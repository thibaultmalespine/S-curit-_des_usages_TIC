import subprocess


with open("Corpus_des_mots_francais_propre-UTF8.txt", "r") as f:

    for ligne in f:
        motdepasse = ligne.strip()

        commande = subprocess.Popen("unzip -P %s -o " \
        "archive.zip 2> /dev/stdout"%motdepasse, shell=True,stdout=subprocess.PIPE)
        (resultat, ignorer) = commande.communicate()
        # la variable resultat contient la sortie de la commande


        if commande.returncode == 0:
            print(motdepasse)
            break
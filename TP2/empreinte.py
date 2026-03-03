import subprocess
import sys

# Récupérer le chemin du fichier
if(len(sys.argv) < 2):
    print('Veuillez passer le chemin du fichier en argument !')
    exit(0)

(nom_prog, fichier) = sys.argv

# Lire le fichier en mode binaire
with open(fichier, 'rb') as f:

    # Calculer l'empreinte à partir du binaire
    commande_digest = subprocess.Popen(['openssl', 'dgst', '-sha1'],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    commande_digest.stdin.write(f.read())
    commande_digest.stdin.close()
    sortie = commande_digest.stdout.read()
    print("empreinte du fichier d'origine : " + sortie)
    
    
    # Modifier un bit random du binaire


    # Calculer l'empreinte à partir du binaire modifié
    commande_digest = subprocess.Popen(['openssl', 'dgst', '-sha1'],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    commande_digest.stdin.write("binaire modifier à mettre ici")
    commande_digest.stdin.close()
    sortie = commande_digest.stdout.read()
    print("empreinte du fichier modifié d'un bit : " + sortie)
    
import sys 
import subprocess
import hashlib
import re
import os

if len(sys.argv) < 2:
    print("Passez le chemin de l'archive en argument !")
    exit(0) 

path = sys.argv[1]

# Extraire les fichiers
subprocess.run(["unzip", path, "-d", "exo14"])

# Récupérer leur nom
fichier = ""
fichier_md5 = ""
fichier_sha256 = ""

pattern_md5 = re.compile(r'\.MD5')
pattern_sha256 = re.compile(r'\.SHA256')

for f in os.listdir('exo14'):
    # Récupérer le fichier MD5
    if pattern_md5.search(f):
        fichier_md5 = f
    # Récupérer le fichier SHA256
    elif pattern_sha256.search(f):
        fichier_sha256 = f
    # Récupérer le fichier à hasher
    else:
        fichier = f
    

# Calculer la valeur du hash MD5
h = hashlib.md5()

with open(fichier, "rb") as f:
    for block in iter(lambda : f.read(8192), b""):
        h.update(block)

hash_md5 = h.hexdigest()


# Calculer la valeur du hash SHA256
h = hashlib.sha256()

with open(fichier, "rb") as f:
    for block in iter(lambda : f.read(8192), b""):
        h.update(block)

hash_sha256 = h.hexdigest()


# Comparer les valeurs calculées avec les valeurs de l'archive
with open("exo14/"+fichier_md5, "r") as f:
    if (hash_md5 == f.read()):
        print("Valeur du hash MD5 correct")

with open("exo14/"+fichier_sha256, "r") as f:
    if (hash_sha256 == f.read()):
        print("Valeur du hash SHA256 correct")




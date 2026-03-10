import hashlib
import subprocess

# Créer la passphrase
passphrase = input('Entrée votre passphrase : ').strip()

# La hasher avec sha256
cypher_key = hashlib.sha256(passphrase.encode()).hexdigest()[:32] # encode() car sha256 attends des octets en entré, # hexigest() pour une écriture hexa, [:32] pour les 32 premiers caractères soit 128 bits

# vecteur d'initialisation
iv = subprocess.run(["openssl", "rand", "-hex", "16"], capture_output=True, text=True).stdout.strip()

# encodage du document
subprocess.run(["openssl", "enc", "-aes-128-cbc", "-in", "document.txt", "-out", "doc_chiffre.enc", "-K", cypher_key, "-iv", iv])

# chiffrage de la passphrase
cypher_passphrase = subprocess.run(["openssl", "pkeyutl", "-encrypt", "-pubin", "-inkey", "rsa_pub.pem"], input=passphrase.encode(), capture_output=True)

# écriture de la passphrase chiffrée dans un fichier txt
with open("passphrase_chiffree.txt", "wb") as f:
    f.write(cypher_passphrase.stdout)
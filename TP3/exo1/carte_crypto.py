import subprocess

id_proprio = input('entrer votre nom: ').strip()
email_proprio = input('entrer votre email: ').strip()

carte_clair = id_proprio+email_proprio

with open("carte_clair.txt", "w") as f:
    f.write(carte_clair)

subprocess.run(["openssl", "pkeyutl" ,"-sign" ,"-inkey", "rsa_priv.pem", "-in", "carte_clair.txt", "-out", "signature.sig"])

import sys 
import subprocess

if len(sys.argv) < 2:
    print("Passez le chemin du fichier en argument !")
    exit(0) 

path = sys.argv[1]

subprocess.run(["python3", "générateur_empreinte_MD5.py", path])
subprocess.run(["python3", "générateur_empreinte_SHA256.py", path])

subprocess.run(["zip", f"{path}.zip", path, f"{path}.MD5", f"{path}.SHA256"])

subprocess.run(["rm", f"{path}.MD5", f"{path}.SHA256"])
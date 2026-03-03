import hashlib
import sys 

if len(sys.argv) < 2:
    print("Passez le chemin du fichier en argument !")
    exit(0) 

path = sys.argv[1]

h = hashlib.sha256()

with open(path, "rb") as f:
    for block in iter(lambda : f.read(8192), b""):
        h.update(block)

h = h.hexdigest()

with open(path+".SHA256","w") as f:
    f.write(h)

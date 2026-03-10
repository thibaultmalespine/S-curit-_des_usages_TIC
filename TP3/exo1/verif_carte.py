import subprocess

result = subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", "rsa_pub.pem", "-in", "carte_clair.txt", "-sigfile", "signature.sig"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
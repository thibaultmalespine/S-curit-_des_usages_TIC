import getpass
import string

password = getpass.getpass("Mot de passe :")    

taille = 5

for symbole1 in string.printable:
    for symbole2 in string.printable:
        for symbole3 in string.printable:
            for symbole4 in string.printable:
                for symbole5 in string.printable:
                    if symbole1 == password[0] and symbole2 == password[1] and symbole3 == password[2] and symbole4 == password[3] and symbole5 == password[4]:
                        print(symbole1+symbole2+symbole3+symbole4+symbole5)


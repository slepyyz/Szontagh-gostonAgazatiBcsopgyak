def bekeres():
    print("I/A, B:")
    email1=input(f"\tEmail cím: ")
    email2=input(f"\tEmail cím még egyszer: ")
    jelszo=input(f"\tJelszó: ")
    if email1==email2 and jelszo != "":
        print("I/C:")
        print(f"\tSikeres bejelentkezés {email1}!")
    elif jelszo=="":
        print("I/C:")
        print(f"\tSikertelen bejelentkezés (üres jelszó).")
    else:
        print("I/C:")
        print(f"\tSikertelen bejelentkezés (email címek nem egyeznek).")
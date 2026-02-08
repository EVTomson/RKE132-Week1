#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>!"
#lõpp!

first_name = input("Enter your first name:")
last_name = input("Enter your last name:")
#print("Hello, " + first_name + "!")


#f-string
print(f"Hello, {first_name} {last_name}!")


#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitab teda ja nime ja perekonnanimega.
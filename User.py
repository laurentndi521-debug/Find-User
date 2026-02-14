choix=""
users=[]

# ----------------------------------------
# fonction pour afficher le menu
# -----------------------------------------
def afficherMenu ():
    print ("""                               
           
           """)
    print (   
"""=================================
BIENVENU DANS NOTRE PROGRAMME
=================================         
'Faites un choix dans le menu
1.Ajouter une personne
2.Modifier une personne
3.Supprimer une personne
4.Rechercher une personne
5.Afficher tout le monde.
6.Quitter. """)

# --------------------------------------------
# Fonction pour ajouter une personne
# ---------------------------------------------
def addUser():
    print ("=============Ajouter une personne===================")
    nom=input("Entrez votre nom: ")
    prenom=input("Entrez votre Prénom: ")
    age=int(input("Entrez votre age : "))    

    user={
        "nom": nom,
        "prenom": prenom,
        "age":age
    }
    users.append(user)
    print('Vos informations ont été enregistrées.')
    print ("""                               
           
           """)

# --------------------------------------------------
# Fonction pour rechercher une personne par son nom
# ----------------------------------------------------
def searchUser(nom):
    for user in users:
        if user["nom"]==nom:
            return user
    return None


# ----------------------------------------------
# Fonction pour modifier une personne
# ---------------------------------------------
def updateUser():
    print ("=============Modifier une personne===================")
    nom=input("Le nom de la personne à modifier : ")
    user=searchUser(nom)

    if user:
        newNom=input("Votre nouveau Nom: ")
        newPrenom=input("Votre nouveau Prenom: ")
        newAge=input("Votre nouvel age: ")
        user["nom"]=newNom
        user["prenom"]=newPrenom
        user["age"]=newAge
        print("De nouvelles données ont été saisies.")
        print ("""                               
           
           """)
    else:
        print("Cette personne n'existe pas")
        print ("""                               
           
           """)

# --------------------------------------------
# Fonction pour supprimer une personne
# ---------------------------------------
def deleteUser():
    print ("=============Supprimer une personne===================")
    nom=input("Entrez le nom de la personne à supprimer :")
    user=searchUser(nom)

    if user:
        users.remove(user)
        print("Cette personne a été supprimée")
        print ("""                               
           
           """)
    else:
        print("Cette personne n'existe pas")
        print ("""                               
           
           """)


# ---------------------------------------------------
# Fonction pour rechercher et afficher une personne
# ------------------------------------------------
def displayUser():
    print ("=============Rechercher une personne===================")
    nom=input("Entrez le nom de la personne que vous recherchez: ")
    user=searchUser(nom)
    if user:
        print("Cette personne existe")
        print (f"Nom : {user["nom"]}")
        print (f"Prenom : {user["prenom"]}")
        print (f"age : {user["age"]}")
        print ("""                               
           
           """)
    else:
        print("Cette personne n'existe pas ")
        print ("""                               
           
           """)
# ---------------------------------------------------
# Fonction pour afficher tout le monde
# ------------------------------------------------
def displayAllUser():
    print ("=============Afficher la liste===================")
    for user in users:
        if user:
            print ("Nom:",user["nom"], " ====> Prénom: ", user["prenom"], "====> Age: ",user["age"] )
        else:
            print("La liste est vide")
            print ("""                               
           
           """)
    
       
# Fonction pour sortir du programme
def leave():
    print("vous êtes sorti du programme")



def main():
    while True:
        afficherMenu()
        choix=input("FAITES VOTRE CHOIX:")
        match choix:
            case "1":
                addUser()
            case "2":
                updateUser()
            case "3":
                deleteUser()
            case "4":
                displayUser()
            case "5":
                displayAllUser()
            case "6":
                leave()
            case _:
                main()
    


main()






AGE_MIN = 16
MATRICULE_EXISTANT = "ETU001"

matricule = input("Entrez le matricule : ")
nom = input("Entrez le nom : ")
prenom = input("Entrez le prénom : ")
age = int(input("Entrez l'âge : "))
filiere = input("Entrez la filière : ")

if age < AGE_MIN:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans")
elif matricule == MATRICULE_EXISTANT:
    print("Erreur : ce matricule existe déjà")
else:
    print("Étudiant enregistré avec succès")
    print("----- RÉSUMÉ -----")
    print("Matricule :", matricule)
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Âge :", age)
    print("Filière :", filiere)
choix = 0
while choix != 7:
    print("========================================")
    print(" GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")
    choix = int(input("Votre choix : "))

    if choix == 7:
        print("Au revoir !")
    elif choix >= 1 and choix <= 6:
        print("Fonctionnalité bientôt disponible")
    else:
        print("Choix invalide")    

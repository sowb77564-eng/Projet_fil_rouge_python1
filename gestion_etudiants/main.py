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
AGE_MIN = 16
SEUIL_ADMISSION = 10
FILIERES = ("GELO", "SRT", "DevWeb")

etudiants = []


def afficher_menu():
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
    print("8. Afficher un étudiant par son indice")
    print("9. Vérifier si un étudiant est dans la liste")
    print("10. Trier les étudiants")
    print("========================================")


def ajouter_etudiant(etudiants):
    nombre = int(input("Combien d'étudiants voulez-vous ajouter ? "))
    for i in range(nombre):
        print("--- Étudiant", i + 1, "---")
        matricule = input("Entrez le matricule : ")
        nom = input("Entrez le nom : ")
        prenom = input("Entrez le prénom : ")
        age = int(input("Entrez l'âge : "))
        print("Filières disponibles :", FILIERES)
        print("Nombre de filières :", len(FILIERES))
        filiere = input("Entrez la filière : ")

        existe = False
        for e in etudiants:
            if e["matricule"] == matricule:
                existe = True

        if age < AGE_MIN:
            print("Erreur : l'âge doit être supérieur ou égal à 16 ans")
        elif existe:
            print("Erreur : ce matricule existe déjà")
        elif filiere not in FILIERES:
            print("Erreur : cette filière n'existe pas")
        else:
            etudiant = {
                "matricule": matricule,
                "nom": nom,
                "prenom": prenom,
                "age": age,
                "filiere": filiere
            }
            etudiants.append(etudiant)
            print("Étudiant enregistré avec succès")
            print("----- RÉSUMÉ -----")
            print("Matricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prénom :", etudiant["prenom"])
            print("Âge :", etudiant["age"])
            print("Filière :", etudiant["filiere"])


def afficher_etudiants(etudiants):
    print("----- LISTE DES ÉTUDIANTS -----")
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré")
    else:
        for e in etudiants:
            print(e["matricule"], e["prenom"], e["nom"], e["age"], e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))


def rechercher_etudiant(etudiants):
    matricule = input("Entrez le matricule à rechercher : ")
    trouve = False
    for e in etudiants:
        if e["matricule"] == matricule:
            trouve = True
            print("Étudiant trouvé :", e["prenom"], e["nom"], e["age"], e["filiere"])
    if not trouve:
        print("Aucun étudiant avec ce matricule")


def calculer_moyenne(notes):
    total = 0
    for note in notes.values():
        total += note
    return total / len(notes)

moyenne_trois_notes = lambda a, b, c: (a + b + c) / 3

def saisir_notes(etudiants):
    matricule = input("Entrez le matricule de l'étudiant : ")
    trouve = False
    for e in etudiants:
        if e["matricule"] == matricule:
            trouve = True
            notes = {}
            for matiere in ("Python", "Mathématiques", "Anglais"):
                note = -1
                while note < 0 or note > 20:
                    note = float(input("Note de " + matiere + " (entre 0 et 20) : "))
                    if note < 0 or note > 20:
                        print("Erreur : la note doit être comprise entre 0 et 20")
                notes[matiere] = note
            e["notes"] = notes
            e["moyenne"] = calculer_moyenne(notes)
            print("Moyenne :", round(e["moyenne"], 2))
            print("Notes enregistrées avec succès")
    if not trouve:
        print("Aucun étudiant avec ce matricule")


def generer_bulletin(etudiants):
    matricule = input("Entrez le matricule : ")
    trouve = False
    for e in etudiants:
        if e["matricule"] == matricule:
            trouve = True
            if "notes" not in e:
                print("Les notes de cet étudiant ne sont pas encore enregistrées")
            else:
                print("==================================")
                print("         BULLETIN DE NOTES")
                print("==================================")
                print("Matricule :", e["matricule"])
                print("Nom :", e["nom"])
                print("Prénom :", e["prenom"])
                print("Matières \t Notes")
                print("----------------------------------")
                for matiere, note in e["notes"].items():
                    print(matiere, "\t", note)
                print("----------------------------------")
                print("Moyenne générale :", round(e["moyenne"], 2))
                decision = "ADMIS" if e["moyenne"] >= SEUIL_ADMISSION else "AJOURNÉ"
                print("Décision :", decision)
                print("==================================")
    if not trouve:
        print("Aucun étudiant avec ce matricule")


def statistiques_classe(etudiants):
    evalues = []
    for e in etudiants:
        if "moyenne" in e:
            evalues.append(e)

    admis = 0
    ajournes = 0
    total = 0
    for e in evalues:
        total += e["moyenne"]
        if e["moyenne"] >= SEUIL_ADMISSION:
            admis += 1
        else:
            ajournes += 1

    print("==================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", len(evalues))
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)

    if len(evalues) == 0:
        print("Aucun étudiant évalué pour le moment")
    else:
        moyennes = []
        for e in evalues:
            moyennes.append(e["moyenne"])
        print("Moyenne de la classe :", round(total / len(evalues), 2))
        print("Meilleure moyenne :", round(max(moyennes), 2))
        print("Plus faible moyenne :", round(min(moyennes), 2))
        print("Étudiants ayant une moyenne >= 15 :")
        for e in evalues:
            if e["moyenne"] >= 15:
                print("-", e["prenom"], e["nom"], ":", round(e["moyenne"], 2))
    print("==================================")

# Test de la fonction lambda
print("Test lambda : moyenne de 12, 14 et 18 =", 
round(moyenne_trois_notes(12, 14, 18), 2))

choix = 0
while choix != 7:
    afficher_menu()
    choix = int(input("Votre choix : "))

    if choix == 1:
        ajouter_etudiant(etudiants)
    elif choix == 2:
        afficher_etudiants(etudiants)
    elif choix == 3:
        rechercher_etudiant(etudiants)
    elif choix == 4:
        saisir_notes(etudiants)
    elif choix == 5:
        generer_bulletin(etudiants)
    elif choix == 6:
        statistiques_classe(etudiants)
    elif choix == 7:
        print("Au revoir !")
    elif choix == 8:
        indice = int(input("Entrez l'indice de l'étudiant : "))
        if indice >= 0 and indice < len(etudiants):
            e = etudiants[indice]
            print(e["matricule"], e["prenom"], e["nom"], e["age"], e["filiere"])
        else:
            print("Indice invalide")
    elif choix == 9:
        matricule = input("Entrez le matricule : ")
        matricules = []
        for e in etudiants:
            matricules.append(e["matricule"])
        if matricule in matricules:
            print("Cet étudiant appartient à la liste")
        else:
            print("Cet étudiant n'appartient pas à la liste")
    elif choix == 10:
        critere = input("Trier par (nom, prenom, age, filiere) : ")
        if critere in ("nom", "prenom", "age", "filiere"):
            etudiants.sort(key=lambda e: e[critere])
            for e in etudiants:
                print(e["matricule"], e["prenom"], e["nom"], e["age"], e["filiere"])
        else:
            print("Critère invalide")
    else:
        print("Choix invalide")
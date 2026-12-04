taches = []


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher  4. Modifier  5. Supprimer  6. Terminer  0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")


def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i].lower():
            print(f"{i + 1}. {taches[i]}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")
        def rechercher_tache():
          mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i].lower():
            print(f"{i + 1}. {taches[i]}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


def choisir_numero():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return None
    afficher_taches()
    texte = input("Numéro de la tâche : ").strip()
    if not texte.isdigit():
        print("Erreur : tape un nombre.")
        return None
    numero = int(texte)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro n'existe pas.")
        return None
    return numero - 1


def modifier_tache():
    i = choisir_numero()
    if i is not None:
        nouveau = input("Nouveau titre : ").strip()
        if nouveau == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches[i]["titre"] = nouveau
            print("Tâche modifiée.")


def supprimer_tache():
    i = choisir_numero()
    if i is not None:
        reponse = input(f"Supprimer « {taches[i]['titre']} » ? (o/n) : ").strip().lower()
        if reponse == "o":
            taches.pop(i)
            print("Tâche supprimée.")
        else:
            print("Suppression annulée.")


def terminer_tache():
    i = choisir_numero()
    if i is not None:
        taches[i]["etat"] = "Terminée"
        print("Tâche marquée comme terminée.")

choix = ""
while choix != "0":
    afficher_menu()
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        terminer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Option invalide.")
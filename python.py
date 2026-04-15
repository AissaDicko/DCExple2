# Liste vide pour stocker les tâches
taches = []

def ajouter_tache():
    tache = input("Entre une nouvelle tâche : ")
    taches.append(tache)
    print("Tâche ajoutée ✅")

def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment 😴")
    else:
        print("\n📋 Liste des tâches :")
        for i, t in enumerate(taches, 1):
            print(f"{i}. {t}")

def supprimer_tache():
    afficher_taches()
    try:
        num = int(input("Numéro de la tâche à supprimer : "))
        if 1 <= num <= len(taches):
            taches.pop(num - 1)
            print("Tâche supprimée 🗑️")
        else:
            print("Numéro invalide ❌")
    except:
        print("Erreur de saisie ❌")

while True:
    print("\n--- MENU ---")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Supprimer une tâche")
    print("4. Quitter")

    choix = input("Choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        supprimer_tache()
    elif choix == "4":
        print("Bye 👋")
        break
    else:
        print("Choix invalide ❌")
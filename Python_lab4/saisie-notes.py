def saisir_notes(maximum=10, lire=input, afficher=print):
    """Lit au plus `maximum` notes valides entre 0 et 20 ('fin' pour arrêter)."""
    notes = []
    compteur = 0  # nombre de notes valides saisies

    while compteur < maximum:
        saisie = lire(f"Note {compteur + 1}/{maximum} (ou 'fin') : ").strip().lower()

        if saisie == "fin":
            break  # le bloc else ne sera pas exécuté

        try:
            note = float(saisie.replace(",", "."))
        except ValueError:
            afficher("Entrée invalide : tapez un nombre.")
            continue  # on recommence sans augmenter le compteur

        if not 0 <= note <= 20:
            afficher("La note doit être comprise entre 0 et 20.")
            continue

        notes.append(note)
        compteur += 1
    else:
        afficher(f"Limite de {maximum} notes atteinte.")

    return notes


def calculer_moyenne(notes):
    """Retourne la moyenne, ou None si la liste est vide."""
    return sum(notes) / len(notes) if notes else None


def mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def main():
    notes = saisir_notes()
    moyenne = calculer_moyenne(notes)

    if moyenne is None:
        print("Aucune note saisie.")
    else:
        print(f"Moyenne : {moyenne:.2f}/20")
        print(f"Mention : {mention(moyenne)}")


if __name__ == "__main__":
    main()
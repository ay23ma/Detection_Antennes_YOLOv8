
"""Détection et comptage automatique des antennes télécoms avec YOLOv8."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from ultralytics import YOLO


# Classes du dataset
NOMS = {
    0: "panneau_sectoriel",
    1: "parabole_fh",
    2: "antenne_omnidirectionnelle"
}

# Seuils de confiance utilisés pour le comptage
SEUILS = {
    0: 0.35,
    1: 0.35,
    2: 0.15
}


def main():
    # Paramètres d'exécution
    parser = argparse.ArgumentParser(
        description="Détection et comptage des antennes avec YOLOv8"
    )

    parser.add_argument(
        "--model",
        required=True,
        help="Chemin du modèle entraîné (best.pt)"
    )

    parser.add_argument(
        "--source",
        required=True,
        help="Chemin d'une image ou d'un dossier d'images"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Chemin du fichier CSV de sortie"
    )

    parser.add_argument(
        "--imgsz",
        type=int,
        default=960,
        help="Résolution utilisée pour la détection (défaut : 960)"
    )

    args = parser.parse_args()

    # Charger le modèle
    modele = YOLO(args.model)
    source = Path(args.source)

    extensions = {".jpg", ".jpeg", ".png"}

    # Liste des images à traiter
    if source.is_dir():
        images = sorted(
            fichier
            for fichier in source.iterdir()
            if fichier.suffix.lower() in extensions
        )

    elif source.is_file():
        if source.suffix.lower() not in extensions:
            raise ValueError("Format d'image non pris en charge.")
        images = [source]

    else:
        raise FileNotFoundError(
            f"Source introuvable : {source}"
        )

    if not images:
        raise ValueError("Aucune image trouvée.")

    resultats = []

    # Analyser chaque image
    for image in images:

        prediction = modele.predict(
            source=str(image),
            conf=min(SEUILS.values()),
            imgsz=args.imgsz,
            verbose=False
        )[0]

        compte = Counter()

        # Filtrer les détections par classe
        for boite in prediction.boxes:

            classe = int(boite.cls.item())
            confiance = float(boite.conf.item())

            if (
                classe in SEUILS
                and confiance >= SEUILS[classe]
            ):
                compte[classe] += 1

        # Comptage par classe
        ligne = {"image": image.name}

        for classe, nom in NOMS.items():
            ligne[nom] = compte[classe]

        ligne["total"] = sum(compte.values())

        resultats.append(ligne)

        print(
            f"{image.name} : "
            f"{ligne['total']} antenne(s) détectée(s)"
        )

    # Créer le fichier CSV
    sortie = Path(args.output)
    sortie.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    colonnes = [
        "image",
        *NOMS.values(),
        "total"
    ]

    with open(
        sortie,
        "w",
        newline="",
        encoding="utf-8"
    ) as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=colonnes
        )

        writer.writeheader()
        writer.writerows(resultats)

    # Bilan du comptage
    print("\n=== RÉSULTATS DU COMPTAGE ===")
    print("Images analysées :", len(resultats))

    for nom in NOMS.values():
        total = sum(
            ligne[nom]
            for ligne in resultats
        )
        print(f"{nom} : {total}")

    print(
        "Total des détections :",
        sum(ligne["total"] for ligne in resultats)
    )

    print("\nFichier CSV enregistré :", sortie)


if __name__ == "__main__":
    main()

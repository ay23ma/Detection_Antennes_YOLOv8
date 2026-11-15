
"""Détection et comptage automatique des antennes télécoms."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from ultralytics import YOLO

NOMS = {
    0: "panneau_sectoriel",
    1: "parabole_fh",
    2: "antenne_omnidirectionnelle"
}

# Seuils provisoires issus du premier essai
SEUILS = {0: 0.35, 1: 0.35, 2: 0.15}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--imgsz", type=int, default=960)
    args = parser.parse_args()

    modele = YOLO(args.model)
    source = Path(args.source)

    extensions = {".jpg", ".jpeg", ".png"}

    if source.is_dir():
        images = sorted(
            p for p in source.iterdir()
            if p.suffix.lower() in extensions
        )
    elif source.is_file():
        images = [source]
    else:
        raise FileNotFoundError(source)

    if not images:
        raise ValueError("Aucune image trouvée.")

    resultats = []

    for image in images:
        prediction = modele.predict(
            source=str(image),
            conf=0.15,
            imgsz=args.imgsz,
            verbose=False
        )[0]

        compte = Counter()

        for boite in prediction.boxes:
            classe = int(boite.cls.item())
            confiance = float(boite.conf.item())

            if classe in SEUILS and confiance >= SEUILS[classe]:
                compte[classe] += 1

        ligne = {"image": image.name}

        for classe, nom in NOMS.items():
            ligne[nom] = compte[classe]

        ligne["total"] = sum(compte.values())
        resultats.append(ligne)

    # Enregistrer les résultats
    sortie = Path(args.output)
    sortie.parent.mkdir(parents=True, exist_ok=True)

    with open(sortie, "w", newline="", encoding="utf-8") as f:
        colonnes = ["image", *NOMS.values(), "total"]
        writer = csv.DictWriter(f, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(resultats)

    print("Images analysées :", len(resultats))
    print("Résultats enregistrés :", sortie)

    for nom in NOMS.values():
        print(nom, ":", sum(r[nom] for r in resultats))


if __name__ == "__main__":
    main()

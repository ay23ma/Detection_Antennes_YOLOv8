"""
Projet : Détection et classification des antennes de télécommunications
Fichier : train.py
Description : Entraînement du modèle YOLOv8.
"""

"""Entraînement de YOLOv8 pour la détection d'antennes télécoms."""

import argparse
from pathlib import Path

from ultralytics import YOLO


def train_model(data_yaml: str, epochs: int, imgsz: int, batch: int):
    """Effectuer le fine-tuning d'un modèle YOLOv8 pré-entraîné."""

    # Vérifier l'existence du fichier de configuration du dataset.
    dataset_path = Path(data_yaml).expanduser().resolve()

    if not dataset_path.is_file():
        raise FileNotFoundError(
            f"Fichier de configuration introuvable : {dataset_path}"
        )

    # Charger les poids pré-entraînés de YOLOv8 Nano.
    model = YOLO("yolov8n.pt")

    # Entraîner le modèle sur les trois classes d'antennes.
    model.train(
        data=str(dataset_path),
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        project="runs/antennes",
        name="yolov8n_train",
        seed=42,
        plots=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Entraîner YOLOv8 sur le dataset d'antennes."
    )

    parser.add_argument("--data", required=True, help="Chemin de data.yaml")
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=8)

    args = parser.parse_args()

    train_model(
        data_yaml=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
    )


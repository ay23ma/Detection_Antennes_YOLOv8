"""Détection et comptage des antennes avec YOLOv8n et YOLOv8s.

Exemples:
  python code_source/demo_compare.py --source "photos/test4.jfif"
  python code_source/demo_compare.py --source "photos" --model both --conf 0.25

Les poids finaux sont dans modeles/.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import cv2
import numpy as np
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = {
    "YOLOv8n": ROOT / "modeles" / "yolov8n_best.pt",
    "YOLOv8s": ROOT / "modeles" / "yolov8s_best.pt",
}
FORMATS = {".jpg", ".jpeg", ".jfif", ".png", ".webp", ".bmp"}
CLASSES = {0: "panneau_sectoriel", 1: "parabole_fh", 2: "antenne_omnidirectionnelle"}


def image_files(source: Path) -> list[Path]:
    if source.is_file():
        if source.suffix.lower() not in FORMATS:
            raise ValueError(f"Extension non prise en charge: {source.suffix}")
        return [source]
    if source.is_dir():
        return sorted(p for p in source.rglob("*") if p.is_file() and p.suffix.lower() in FORMATS)
    raise FileNotFoundError(source)


def read_image(path: Path) -> np.ndarray | None:
    try:
        buffer = np.fromfile(str(path), dtype=np.uint8)
        return cv2.imdecode(buffer, cv2.IMREAD_COLOR) if len(buffer) else None
    except (OSError, ValueError):
        return None


def save_image(path: Path, image: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ok, encoded = cv2.imencode(".jpg", image)
    if not ok:
        raise RuntimeError(f"Impossible d'encoder: {path}")
    encoded.tofile(str(path))


def add_title(image: np.ndarray, title: str) -> np.ndarray:
    result = image.copy()
    cv2.rectangle(result, (0, 0), (result.shape[1], 37), (255, 255, 255), -1)
    cv2.putText(result, title, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (20, 20, 20), 1, cv2.LINE_AA)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Comparaison YOLOv8n / YOLOv8s, avec comptage.")
    parser.add_argument("--source", required=True, type=Path, help="Image ou dossier d'images")
    parser.add_argument("--model", choices=["n", "s", "both"], default="both")
    parser.add_argument("--conf", type=float, default=0.25)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--output", type=Path, default=ROOT / "resultats" / "demonstration")
    args = parser.parse_args()

    if not 0 < args.conf <= 1 or args.imgsz <= 0:
        parser.error("--conf doit appartenir à (0,1] et --imgsz doit être positif.")

    names = ["YOLOv8n", "YOLOv8s"] if args.model == "both" else ["YOLOv8n" if args.model == "n" else "YOLOv8s"]
    for name in names:
        if not WEIGHTS[name].is_file():
            parser.error(f"Poids manquants: {WEIGHTS[name]}. Voir modeles/README.md.")

    models = {name: YOLO(str(WEIGHTS[name])) for name in names}
    photos = image_files(args.source.expanduser())
    if not photos:
        parser.error("Aucune image trouvée.")

    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    for i, photo in enumerate(photos, 1):
        original = read_image(photo)
        if original is None:
            print(f"Image non lisible, ignorée : {photo}")
            continue

        images = [add_title(original, "IMAGE ORIGINALE")]
        for name, model in models.items():
            prediction = model.predict(
                source=original, conf=args.conf, imgsz=args.imgsz, device=args.device,
                verbose=False
            )[0]
            counts = {cls: 0 for cls in CLASSES}
            if prediction.boxes is not None:
                for cls in prediction.boxes.cls.int().cpu().tolist():
                    if cls in counts:
                        counts[cls] += 1

            total = sum(counts.values())
            results.append({
                "image": photo.name, "modele": name,
                "panneau_sectoriel": counts[0], "parabole_fh": counts[1],
                "antenne_omnidirectionnelle": counts[2],
                "total": total, "seuil_confiance": args.conf,
            })
            print(f"{photo.name} | {name} : panneaux={counts[0]}, FH={counts[1]}, OMNI={counts[2]}, TOTAL={total}")
            annotated = prediction.plot()
            save_image(args.output / f"{i:03d}_{photo.stem}_{name}.jpg", annotated)
            images.append(add_title(annotated, f"{name} P:{counts[0]} FH:{counts[1]} OMNI:{counts[2]}"))

        comparison = np.concatenate(images, axis=1)
        save_image(args.output / f"{i:03d}_{photo.stem}_comparaison.jpg", comparison)

    if results:
        target = args.output / "comptage_antennes.csv"
        with target.open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        print(f"\nTerminé. Images annotées et CSV : {args.output}")
    else:
        print("Aucune image exploitable.")


if __name__ == "__main__":
    main()

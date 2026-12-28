# Augmentation des données et analyse des erreurs

## Comment les images varient pendant l’entraînement

Sur une photo prise de loin, une antenne peut occuper à peine quelques pixels. Pour apprendre à la reconnaître à différentes distances, YOLO agrandit ou réduit les images pendant l’entraînement. Il fait aussi varier la lumière et les couleurs.

Les deux modèles utilisent les mêmes réglages.

| Transformation | Réglage | Effet sur la photo |
|---|---|---|
| Teinte et saturation | `hsv_h = 0,015`, `hsv_s = 0,7` | Les couleurs changent légèrement de teinte et deviennent plus ou moins vives. |
| Luminosité | `hsv_v = 0,4` | La photo devient plus claire ou plus sombre. |
| Échelle | `scale = 0,5` | Les antennes paraissent plus proches ou plus éloignées. |
| Translation | `translate = 0,1` | Le pylône se décale dans l’image. |
| Retournement horizontal | `fliplr = 0,5` | Une fois sur deux en moyenne, la gauche et la droite sont inversées. |
| Mosaïque | `mosaic = 1,0`, `close_mosaic = 10` | Quatre photos sont réunies en une seule. Cette transformation est désactivée pendant les 10 dernières époques. |

Ces variations modifient aussi la couleur du ciel. Elles ne remplacent pas le ciel et ne reproduisent pas spécifiquement un contre-jour.

<details>
<summary>Vérifier les réglages des deux modèles</summary>

Les réglages sont enregistrés dans le champ `train_args` des [modèles publiés](../modeles/). Les deux entraînements utilisent une taille d’image de 640 pixels, des lots de 16 images et un maximum de 80 époques. Le fichier `args.yaml` qui indique des lots de 8 correspond à un autre essai de YOLOv8n sur CPU.

La rotation, le cisaillement, la perspective, le retournement vertical, MixUp, CutMix et Copy-Paste sont désactivés. Ces réglages ne permettent pas de savoir quelles transformations ont été appliquées à chaque photo.

Pour les consulter, exécute ce code depuis la racine du dépôt.

```python
from ultralytics import YOLO

cles = "imgsz batch epochs hsv_h hsv_s hsv_v scale translate fliplr mosaic close_mosaic degrees shear perspective flipud mixup cutmix copy_paste".split()
for taille in ("n", "s"):
    modele = YOLO(f"modeles/yolov8{taille}_best.pt")
    parametres = modele.ckpt["train_args"]
    print(taille, {cle: parametres.get(cle) for cle in cles})
```

</details>

## Erreurs observées sur le test V10

Les [matrices de confusion](../resultats/Figure11.svg) distinguent les antennes manquées des erreurs de classification. Par exemple, sur 351 paraboles, YOLOv8s en reconnaît 278, en classe une comme panneau et en manque 72. Sur 515 panneaux, il en reconnaît 431, en classe un comme OMNI et en manque 83.

## Résultats des OMNI sur le test V10

| Sur les 57 OMNI annotées | [YOLOv8n](../resultats/matrice_confusion_YOLOv8n.csv) | [YOLOv8s](../resultats/matrice_confusion_YOLOv8s.csv) |
|---|---:|---:|
| OMNI reconnues | 30 | 27 |
| Confondues avec un panneau | 3 | 2 |
| Confondues avec une parabole FH | 0 | 0 |
| Non détectées | 24 | 28 |

Les deux modèles manquent plus souvent les OMNI qu’ils ne les confondent avec une autre antenne. YOLOv8n en reconnaît 52,6 % et YOLOv8s 47,4 %. Ces proportions sont proches des rappels du [tableau par classe](../resultats/comparaison_par_classe.csv). Le rappel est interpolé, tandis que la matrice compte les antennes une par une.

La précision, le rappel et la matrice utilisent le même seuil pour chaque modèle (0,2022 pour YOLOv8n et 0,2322 pour YOLOv8s). L’AP50 prend en compte plusieurs seuils et atteint 50,7 % pour YOLOv8n et 49,1 % pour YOLOv8s.

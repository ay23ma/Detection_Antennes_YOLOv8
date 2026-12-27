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

## Quatre exemples d’erreurs sur le jeu de test

Pour chaque photo, on compare les annotations de V9 aux prédictions de YOLOv8s visibles dans les images `val_batch*_pred.jpg`. Certaines prédictions peuvent être filtrées avant l’affichage.

### Deux panneaux éloignés (`v9c_0771`, lot 0, au centre)

Les deux panneaux au sommet du pylône n’apparaissent pas dans les prédictions. Chacun ne mesure que 0,4 % de la largeur de la photo, soit environ 2,6 pixels sur une image de 640 pixels de large. À cette taille, les contours sont difficiles à distinguer.

### Une seule parabole repérée sur deux (`v9c_0767`, lot 1, en haut au centre)

Seule la parabole du haut est repérée. Celle du bas occupe 0,7 % de la largeur de la photo et se confond avec la structure métallique.

### Deux antennes OMNI parmi les panneaux (`v9c_0698`, lot 0, au milieu à droite)

Les annotations indiquent six panneaux et deux antennes omnidirectionnelles (OMNI). Le modèle affiche des panneaux, mais aucune OMNI. Les tiges fines sont difficiles à distinguer des supports du pylône.

### Deux détections en trop sur un toit (`v9c_0681`, lot 1, en bas à gauche)

Trois panneaux sont annotés en hauteur. Le modèle ajoute deux cadres au pied du mât central. Ils comptent comme des faux positifs dans l’évaluation. Une vérification de la photo permettrait de savoir si les annotations sont complètes.

## Pourquoi les OMNI sont-elles difficiles à reconnaître ?

D’après les [résultats par classe](../resultats/comparaison_par_classe.csv), les deux modèles reconnaissent environ une OMNI sur trois. Le rappel atteint 33,8 % pour YOLOv8n et 33,7 % pour YOLOv8s.

Les matrices de confusion montrent ce que chaque modèle a prédit pour les 77 OMNI du jeu de test.

| Classe prédite pour les 77 OMNI annotées | [YOLOv8n](../resultats/matrice_confusion_YOLOv8n.csv) | [YOLOv8s](../resultats/matrice_confusion_YOLOv8s.csv) |
|---|---:|---:|
| OMNI | 34 | 32 |
| Panneau sectoriel | 30 | 28 |
| Parabole FH | 4 | 5 |
| Fond (aucune correspondance) | 9 | 12 |

Les modèles confondent plus souvent une OMNI avec un panneau qu’ils ne la manquent complètement. De loin, les deux peuvent avoir une silhouette verticale très proche.

Les matrices et le rappel peuvent utiliser des seuils différents. Le rapport 32/77 ne permet donc pas de recalculer le rappel publié de YOLOv8s.

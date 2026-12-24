# Augmentation des données et analyse des erreurs

## Paramètres des modèles publiés

Les paramètres ci-dessous proviennent du champ `train_args` des deux fichiers de poids publiés dans [modeles](../modeles/). Les deux entraînements indiquent des images de 640 pixels, des lots de 16 et un maximum de 80 époques. Le fichier `args.yaml` d’un essai YOLOv8n sur CPU avec des lots de 8 correspond à une autre exécution.

| Transformation | Paramètre | YOLOv8n | YOLOv8s |
|---|---|---:|---:|
| Teinte | `hsv_h` | 0,015 | 0,015 |
| Saturation | `hsv_s` | 0,7 | 0,7 |
| Luminosité | `hsv_v` | 0,4 | 0,4 |
| Changement d’échelle | `scale` | 0,5 | 0,5 |
| Translation | `translate` | 0,1 | 0,1 |
| Retournement horizontal | `fliplr` | 0,5 | 0,5 |
| Mosaïque | `mosaic` | 1,0 | 1,0 |
| Désactivation prévue de la mosaïque en fin d’entraînement | `close_mosaic` | 10 époques | 10 époques |

Les réglages de rotation, cisaillement, perspective, retournement vertical, MixUp, CutMix et Copy-Paste sont à zéro dans les deux modèles.

Les variations de luminosité et de couleur exposent le modèle à différents éclairages et à des variations de la couleur du ciel. Le changement d’échelle fait varier la taille apparente des antennes. La mosaïque combine plusieurs scènes et peut rendre les objets plus petits. Ces réglages ne démontrent ni une simulation spécifique du contre-jour, ni un remplacement du ciel. Ils indiquent les transformations configurées, sans préciser lesquelles ont été appliquées à chaque photo.

Pour vérifier les paramètres depuis la racine du dépôt avec les modèles du projet, utiliser le code suivant.

```python
from ultralytics import YOLO

cles = "imgsz batch epochs hsv_h hsv_s hsv_v scale translate fliplr mosaic close_mosaic degrees shear perspective flipud mixup cutmix copy_paste".split()
for taille in ("n", "s"):
    modele = YOLO(f"modeles/yolov8{taille}_best.pt")
    parametres = modele.ckpt["train_args"]
    print(taille, {cle: parametres.get(cle) for cle in cles})
```

## Erreurs observées sur le jeu de test

Les quatre cas ci-dessous comparent les fichiers d’annotation de TEST V9 aux prédictions affichées par YOLOv8s dans les planches `val_batch*_pred.jpg` de la réévaluation. Une détection absente de la planche peut avoir été filtrée avant l’affichage.

### Deux panneaux lointains manqués — `v9c_0771`

Les deux panneaux au sommet du pylône ne sont pas repérés. Chacun occupe 0,4 % de la largeur de la photo, soit environ 2,6 pixels pour une largeur de 640 pixels. À cette échelle, les contours sont difficiles à distinguer.

Repère dans les planches des annotations et des prédictions du lot 0 (centre).

### Une parabole sur deux repérée — `v9c_0767`

Deux paraboles sont annotées en haut du pylône. Seule celle du haut apparaît dans les prédictions affichées. La plus basse mesure 0,7 % de la largeur de la photo et se distingue peu de la structure métallique.

Repère dans les planches des annotations et des prédictions du lot 1 (en haut au centre).

### Deux OMNI au milieu des panneaux — `v9c_0698`

Les annotations indiquent six panneaux et deux OMNI. Le modèle affiche des panneaux, mais aucune OMNI. Les éléments fins se superposent visuellement aux supports. Une occultation partielle est plausible, sans être démontrée.

Repère dans les planches des annotations et des prédictions du lot 0 (au milieu à droite).

### Des détections en plus sur le toit — `v9c_0681`

Trois panneaux sont annotés en hauteur. Deux cadres supplémentaires apparaissent au pied du mât central. Ils correspondent à des faux positifs au regard des annotations. Il faut vérifier ces équipements avant de conclure à une erreur du modèle.

Repère dans les planches des annotations et des prédictions du lot 1 (en bas à gauche).

## Pourquoi le rappel des OMNI reste faible

Les [résultats par classe](../resultats/comparaison_par_classe.csv) indiquent un rappel de 33,8 % pour YOLOv8n et de 33,7 % pour YOLOv8s sur les OMNI. Les colonnes OMNI des matrices brutes permettent de distinguer les erreurs de classe des objets sans correspondance.

| Classe prédite pour les 77 OMNI annotées | [YOLOv8n](../resultats/matrice_confusion_YOLOv8n.csv) | [YOLOv8s](../resultats/matrice_confusion_YOLOv8s.csv) |
|---|---:|---:|
| OMNI | 34 | 32 |
| Panneau sectoriel | 30 | 28 |
| Parabole FH | 4 | 5 |
| Fond (aucune correspondance) | 9 | 12 |

Pour les deux modèles, la confusion avec les panneaux est plus fréquente que l’absence de correspondance. Les matrices et le tableau de rappel peuvent utiliser des seuils différents. Le rapport 32/77 ne remplace donc pas le rappel publié de YOLOv8s.

Pour tester l’effet de la distance, on peut comparer les résultats par tranche de taille des rectangles. Pour étudier les occultations, il faut d’abord distinguer les antennes visibles de celles qui sont partiellement cachées, puis comparer le rappel à seuil identique.

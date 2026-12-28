# Résultats du test V10

Les poids V9 ont été évalués sur **100 images** à 640 pixels sur CPU. Les 923 annotations comprennent 515 panneaux, 351 paraboles FH et 57 OMNI. Les tableaux de performances proviennent de `reevaluation_47de60b76035.zip`.

## Comparaison des modèles

- [Mesures globales](comparaison_globale.csv) et [AP50 par classe](comparaison_par_classe.csv)
- [Courbe précision-rappel YOLOv8n](precision_rappel_YOLOv8n.svg) et [courbe YOLOv8s](precision_rappel_YOLOv8s.svg)
- [Temps par image](comparaison_vitesse_CPU.svg) et [taille des modèles](comparaison_taille_modeles.svg)

![Performances V10](comparaison_performances.svg)

![AP50 par classe sur V10](comparaison_ap50_classes.svg)

Les valeurs d’AP50 sont arrondies dans les légendes des courbes. Le ZIP ne contient pas de tableau détaillé de précision, rappel et AP50-95 par classe. Le [notebook 03](../notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) exporte ces mesures lors du recalcul avec [TEST V10](https://drive.google.com/file/d/1jpk2tWWqqXlS7-zDG21OBUrEmiVFvS_b/view) (accès restreint).

## Matrices de confusion

| Modèle | Effectifs | Proportions par classe réelle | Données |
|---|---|---|---|
| YOLOv8n | [Brute](confusion_YOLOv8n.svg) | [Normalisée](confusion_YOLOv8n_normalized.svg) | [CSV](matrice_confusion_YOLOv8n.csv) |
| YOLOv8s | [Brute](confusion_YOLOv8s.svg) | [Normalisée](confusion_YOLOv8s_normalized.svg) | [CSV](matrice_confusion_YOLOv8s.csv) |

Chaque colonne représente une classe réelle et chaque ligne une prédiction. La ligne « fond » correspond aux antennes manquées, la colonne « fond » aux détections sans annotation correspondante. 

Les matrices utilisent le même seuil de confiance que la précision et le rappel de chaque modèle, soit **0,2022 pour YOLOv8n** et **0,2322 pour YOLOv8s** (valeurs arrondies). Le notebook 03 recalcule les [seuils exacts](seuils_F1.csv) sur TEST V10 au maximum de la courbe F1 moyenne lissée, avec Ultralytics 8.4.248. Les matrices utilisent une IoU de 0,50. La diagonale peut différer légèrement du rappel interpolé car elle repose sur des décomptes entiers et tient compte des confusions entre classes.

![Comparaison des matrices normalisées](Figure11.svg)

## Évaluation initiale

Les [résultats V9](https://github.com/ay23ma/Detection_Antennes_YOLOv8/tree/102bad522af6094c75a2ca6de03a480645b1e71a/resultats) restent disponibles. Les deux tests partagent 30 images. Les modèles sont inchangés et les temps CPU dépendent de la machine.

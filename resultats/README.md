# Résultats du test V10

Les deux modèles ont été évalués sur 100 images contenant 515 panneaux, 351 paraboles FH et 57 OMNI. La mAP50 atteint 73,05 % pour YOLOv8n et 74,09 % pour YOLOv8s.

[Comparaison globale](comparaison_globale.csv) · [Résultats par classe](comparaison_par_classe.csv) · [Seuils exacts](seuils_F1.csv)

## Matrices de confusion

![Matrices normalisées par classe réelle](Figure11.svg)

Chaque colonne représente une classe réelle et chaque ligne une prédiction. La ligne « Fond » indique les antennes manquées. La colonne « Fond » donne la répartition des détections sans annotation correspondante.

Le [notebook 03](../notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb) utilise le même seuil pour la précision, le rappel et la matrice de chaque modèle. Le seuil est de 0,2022 pour YOLOv8n et de 0,2322 pour YOLOv8s, avec une IoU de 0,50.

[Effectifs YOLOv8n](matrice_confusion_YOLOv8n.csv) · [Effectifs YOLOv8s](matrice_confusion_YOLOv8s.csv)

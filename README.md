# Détection et classification des antennes de télécommunications

**AYMANE_ESSAADANI : Master ISERT, FST Mohammedia**

Ce projet utilise **YOLOv8n et YOLOv8s** pour repérer et compter trois types d’antennes sur des photos de sites de télécommunications. Pour chaque photo, les deux modèles indiquent la position des antennes et le nombre de panneaux sectoriels, de paraboles FH et d’antennes omnidirectionnelles (OMNI).

## Tester les deux modèles dans Google Colab

[![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb)

1. Ouvrir le notebook **04** avec le bouton ci-dessus.
2. Choisir **Exécution → Tout exécuter**.
3. Choisir la source des photos dans le menu.

| Choix | Photos à tester | Action |
|---|---|---|
| `1` | [10 photos du dépôt](exemples/images/) | Saisir les numéros souhaités, par exemple `1,3,5`, ou `tous` pour tester les 10 photos. |
| `2` | Photos de votre ordinateur | Sélectionner une ou plusieurs images sur le PC. |

Le notebook récupère les modèles depuis GitHub et affiche leurs prédictions. Il télécharge ensuite une archive ZIP avec les images annotées et le fichier `comptage_antennes.csv`. **La démonstration fonctionne sans réentraînement et sans accès à Google Drive.**

Les photos d’exemple servent à comparer les détections et les comptages. Comme elles n’ont pas d’annotations de référence, elles ne servent pas au calcul des performances.

## Résultats sur le jeu de test V10

Les deux modèles entraînés sur V9 ont été évalués sans réentraînement sur **100 images et 923 antennes annotées**, avec une taille d’entrée de 640 pixels.

| Indicateur | YOLOv8n | YOLOv8s |
|---|---:|---:|
| Précision | 77,30 % | **77,43 %** |
| Rappel | **70,43 %** | 70,25 % |
| mAP50 | 73,05 % | **74,09 %** |
| mAP50-95 | 46,59 % | **49,10 %** |
| Temps d’inférence sur CPU par image | **99,86 ms** | 265,53 ms |
| Taille des poids | **6,19 Mio** | 21,46 Mio |

**YOLOv8s** gagne 1,04 point de mAP50 et 2,51 points de mAP50-95. Le rappel est proche de 70 % pour les deux modèles. **YOLOv8n** traite une image environ 2,66 fois plus vite sur le CPU utilisé. Les temps varient selon la machine.

| AP50 par classe | YOLOv8n | YOLOv8s |
|---|---:|---:|
| Panneaux sectoriels | 87,1 % | 87,4 % |
| Paraboles FH | 81,4 % | 85,8 % |
| Antennes OMNI | 50,7 % | 49,1 % |

Les OMNI restent les plus difficiles à reconnaître. Sur le [test initial V9](https://github.com/ay23ma/Detection_Antennes_YOLOv8/tree/102bad522af6094c75a2ca6de03a480645b1e71a/resultats), la mAP50 était de 64,90 % pour YOLOv8n et de 66,04 % pour YOLOv8s. Les poids sont identiques. Les écarts entre V9 et V10 reflètent un changement du jeu d’évaluation.

[Résultats globaux](resultats/comparaison_globale.csv) · [Résultats par classe](resultats/comparaison_par_classe.csv) · [Tableaux et graphiques](resultats/)

### Matrices de confusion

Les matrices utilisent le même seuil de confiance que la précision et le rappel de chaque modèle, soit **0,2022 pour YOLOv8n** et **0,2322 pour YOLOv8s** (valeurs arrondies). [Voir les deux matrices](resultats/Figure11.svg).

Les lignes correspondent aux prédictions et les colonnes aux annotations réelles. La ligne « fond » indique les antennes manquées. La colonne « fond » indique les détections sans antenne correspondante.

| Modèle | Matrice brute | Matrice normalisée | Valeurs |
|---|---|---|---|
| YOLOv8n | [Voir les effectifs](resultats/confusion_YOLOv8n.svg) | [Voir les proportions](resultats/confusion_YOLOv8n_normalized.svg) | [CSV](resultats/matrice_confusion_YOLOv8n.csv) |
| YOLOv8s | [Voir les effectifs](resultats/confusion_YOLOv8s.svg) | [Voir les proportions](resultats/confusion_YOLOv8s_normalized.svg) | [CSV](resultats/matrice_confusion_YOLOv8s.csv) |

[Consulter les paramètres d’augmentation et les quatre erreurs analysées](documentation/augmentations_et_erreurs.md)

## Données et annotation

Les photos prises au téléphone ou trouvées avec Google Images ont été regroupées dans **Roboflow**. Chaque antenne identifiable a été encadrée séparément, même lorsque les rectangles se chevauchent. Les annotations ont ensuite été exportées au format YOLO.

| ID | Classe |
|---|---|
| 0 | `panneau_sectoriel` |
| 1 | `parabole_fh` |
| 2 | `antenne_omnidirectionnelle` |

L’entraînement et la validation utilisent V9. Le test final V10 reprend 30 photos du test V9 et ajoute 70 photos de Depositphotos. Chaque partie comprend un dossier `images/` pour les photos et un dossier `labels/` pour les annotations au format `.txt`.

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Entraînement V9 | 577 | 2 775 | 1 175 | 620 |
| Validation V9 | 100 | 385 | 228 | 78 |
| Test V10 | 100 | 515 | 351 | 57 |
| **Total** | **777** | **3 675** | **1 754** | **755** |

Certaines photos peuvent représenter des sites similaires dans plusieurs parties du jeu de données. Un test sur des sites entièrement nouveaux permettrait de mieux évaluer les performances dans d’autres conditions.

[Consulter les sources des images et la méthode d’annotation](documentation/sources_et_annotation.md)

## Notebooks Google Colab

| Notebook | Ouvrir dans Colab |
|---|---|
| [01 — Entraînement YOLOv8s](notebooks/01_Entrainement_YOLOv8s.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/01_Entrainement_YOLOv8s.ipynb) |
| [02 — Entraînement YOLOv8n](notebooks/02_Entrainement_YOLOv8n_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/02_Entrainement_YOLOv8n_V9.ipynb) |
| [03 — Comparaison YOLOv8n / YOLOv8s](notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) |
| [04 — Démonstration et comptage](notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) |
| [05 — Vérification des images de test](notebooks/05_Verification_Independance_Dataset.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/05_Verification_Independance_Dataset.ipynb) |

Les notebooks **01 et 02** vérifient par défaut les modèles déjà entraînés. Pour relancer un entraînement, activer un GPU dans Colab, régler `CHARGER_DATASET = True` et `REFAIRE_ENTRAINEMENT = True`, puis importer l’archive V9 complète à la demande du notebook.

Le notebook **03** affiche les résultats V10 à l’étape 2. Pour les recalculer, laisser `RECALCULER_TEST = True` et sélectionner le ZIP V10 à l’étape 4. Pour consulter uniquement les résultats publiés, choisir `False`.

Le notebook **05** compare les 100 images de test V10 aux images d’entraînement et de validation V9 pour repérer les doublons et les photos très similaires.

### Archives Google Drive

**Accès pour l’évaluation** : se connecter au compte Google autorisé, télécharger [TEST V10 • 100 images et 923 annotations](https://drive.google.com/file/d/1jpk2tWWqqXlS7-zDG21OBUrEmiVFvS_b/view) et importer le ZIP sans le décompresser dans le [notebook 03](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb). Les archives restent en accès restreint.

Archives de référence

- [Dataset V9 complet — train, valid et test](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk)
- [Test initial V9 — 100 images et leurs annotations](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk)

## Exécution sur PC

Après avoir téléchargé et décompressé le dépôt ou l’avoir cloné, ouvrir un terminal à la racine du projet et exécuter les commandes suivantes pour tester une première photo.

```bash
python -m pip install -r requirements.txt
python code_source/demo_compare.py --source "exemples/images/test1.jpg" --model both
```

Pour traiter toutes les photos d’exemple, utiliser la commande suivante.

```bash
python code_source/demo_compare.py --source "exemples/images" --model both
```

Le script enregistre les images annotées, les comparaisons côte à côte et le fichier `comptage_antennes.csv` dans `resultats/demonstration/`.

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| [`code_source/`](code_source/) | Scripts Python pour l’entraînement, la détection et le comptage |
| [`documentation/`](documentation/) | Origine des photos, méthode d’annotation et répartition des données |
| [`exemples/`](exemples/) | 10 photos pour la démonstration |
| [`modeles/`](modeles/) | Poids entraînés de YOLOv8n et YOLOv8s au format `.pt` |
| [`notebooks/`](notebooks/) | Cinq notebooks utilisables dans Google Colab |
| [`resultats/`](resultats/) | Tableaux CSV, graphiques et matrices de confusion |

[Documentation d’Ultralytics YOLO](https://docs.ultralytics.com/)

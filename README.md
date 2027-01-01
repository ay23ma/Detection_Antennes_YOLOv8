# Détection et classification des antennes de télécommunications

**AYMANE_ESSAADANI : Master ISERT, FST Mohammedia**

Ce projet utilise **YOLOv8n et YOLOv8s** pour repérer et compter trois types d’antennes sur des photos de sites de télécommunications. Pour chaque photo, les deux modèles indiquent la position des antennes et le nombre de panneaux sectoriels, de paraboles FH et d’antennes omnidirectionnelles (OMNI).

## Tester les deux modèles en ligne

[Ouvrir AntennaVision](https://ay23ma.github.io/Detection_Antennes_YOLOv8/)

L’interface web permet de tester YOLOv8n et YOLOv8s sur des photos, de visualiser les détections et de compter les antennes par type, directement dans le navigateur, sans installation ni connexion.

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

Sur les 57 OMNI annotées, YOLOv8n en reconnaît 30 et YOLOv8s en reconnaît 27. Les OMNI restent la classe la plus difficile pour les deux modèles.

[Résultats globaux](resultats/comparaison_globale.csv) · [Résultats par classe](resultats/comparaison_par_classe.csv) · [Résultats V10](resultats/)

### Matrices de confusion

Les matrices utilisent le même seuil de confiance que la précision et le rappel de chaque modèle, soit **0,2022 pour YOLOv8n** et **0,2322 pour YOLOv8s** (valeurs arrondies). [Voir les deux matrices](resultats/Figure11.svg).

Les lignes correspondent aux prédictions et les colonnes aux annotations réelles. La ligne « fond » indique les antennes manquées. La colonne « fond » indique les détections sans antenne correspondante.

[Effectifs YOLOv8n](resultats/matrice_confusion_YOLOv8n.csv) · [Effectifs YOLOv8s](resultats/matrice_confusion_YOLOv8s.csv)

[Consulter les paramètres d’augmentation et les erreurs sur V10](documentation/augmentations_et_erreurs.md)

## Données et annotation

Les photos prises au téléphone ou trouvées avec Google Images ont été regroupées dans **Roboflow**. Chaque antenne identifiable a été encadrée séparément, même lorsque les rectangles se chevauchent. Les annotations ont ensuite été exportées au format YOLO.

| ID | Classe |
|---|---|
| 0 | `panneau_sectoriel` |
| 1 | `parabole_fh` |
| 2 | `antenne_omnidirectionnelle` |

L’entraînement et la validation utilisent V9. L’évaluation porte sur le test V10. Chaque partie comprend un dossier `images/` pour les photos et un dossier `labels/` pour les annotations au format `.txt`.

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Entraînement V9 | 577 | 2 775 | 1 175 | 620 |
| Validation V9 | 100 | 385 | 228 | 78 |
| Test V10 | 100 | 515 | 351 | 57 |
| **Total** | **777** | **3 675** | **1 754** | **755** |

[Consulter les sources des images et la méthode d’annotation](documentation/sources_et_annotation.md)

## Notebooks Google Colab

| Notebook | Ouvrir dans Colab |
|---|---|
| [01 — Entraînement YOLOv8s](notebooks/01_Entrainement_YOLOv8s.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/01_Entrainement_YOLOv8s.ipynb) |
| [02 — Entraînement YOLOv8n](notebooks/02_Entrainement_YOLOv8n_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/02_Entrainement_YOLOv8n_V9.ipynb) |
| [03 — Comparaison YOLOv8n / YOLOv8s](notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb) |
| [04 — Démonstration et comptage](notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) |
| [05 — Vérification des images de test](notebooks/05_Verification_Independance_Dataset.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/05_Verification_Independance_Dataset.ipynb) |

Les notebooks **01 et 02** vérifient par défaut les modèles déjà entraînés. Pour relancer un entraînement, activer un GPU dans Colab, régler `CHARGER_DATASET = True` et `REFAIRE_ENTRAINEMENT = True`, puis importer l’archive V9 complète à la demande du notebook.

Le notebook **03** affiche les tableaux et les matrices V10 dans la même cellule, sans relancer le test. Pour refaire l’évaluation, activer `RECALCULER_TEST = True` à l’étape 1 et importer le ZIP V10 à l’étape 4. Chaque modèle traite les images une seule fois.

Le notebook **05** compare les 100 images de test V10 aux images d’entraînement et de validation V9 pour repérer les doublons et les photos très similaires.

### Archives Google Drive

**Accès pour le recalcul facultatif** : se connecter au compte Google autorisé, télécharger [TEST V10 • 100 images et 923 annotations](https://drive.google.com/file/d/1s0wqj6BDekqMTfwB-j2oTqpynBGOpb--/view) et importer le ZIP sans le décompresser dans le [notebook 03](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb). Les archives restent en accès restreint.

[Données d’entraînement et de validation V9](https://drive.google.com/file/d/10WwKfxgJ3UUg6wiyK3HfmC2g9EnQxbKb/view?usp=drivesdk)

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
| [`resultats/`](resultats/) | Tableaux, seuils et matrices du test V10 |

[Documentation d’Ultralytics YOLO](https://docs.ultralytics.com/)

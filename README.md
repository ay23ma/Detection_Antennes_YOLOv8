# Détection et classification des antennes de télécommunications

**Projet de vision par ordinateur — YOLOv8n et YOLOv8s**

Aymane ESSAADANI — Master ISERT, FST Mohammedia

## Présentation

Ce projet consiste à détecter et compter automatiquement trois types d'antennes sur des photographies de sites de télécommunications :

- les panneaux sectoriels ;
- les paraboles FH ;
- les antennes omnidirectionnelles (OMNI).

Deux modèles, **YOLOv8n** et **YOLOv8s**, ont été entraînés sur le même dataset afin de comparer leurs résultats.

## Démonstration

Le notebook de démonstration permet de tester les deux modèles directement dans Google Colab, sans téléchargement préalable.

[![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb)

1. Cliquer sur **Ouvrir dans Colab** ci-dessus.
2. Choisir **Exécution → Tout exécuter**.
3. Dans le menu affiché, saisir `1` pour tester les photos GitHub ou `2` pour importer des photos du PC. Avec les photos GitHub, saisir les numéros souhaités (ex. `1,3,5`) ou `tous`.

Le notebook affiche les détections des deux modèles, compte les antennes de chaque classe et enregistre les résultats dans un fichier CSV ainsi que des images annotées. Les poids entraînés sont récupérés directement depuis ce dépôt. **Aucun réentraînement ni accès à Google Drive n'est nécessaire pour la démonstration.**

## Dataset et annotation

Les images ont été réunies à partir de photographies prises au téléphone et de photographies recherchées sur Internet. L'annotation a été réalisée **manuellement dans Roboflow** : chaque antenne identifiable a été délimitée par un rectangle (bounding box). Les annotations ont ensuite été exportées au **format YOLO**, sous forme de fichiers `.txt` contenant la classe et les coordonnées normalisées des rectangles.

Les classes utilisées sont :

| ID | Classe |
|---|---|
| 0 | `panneau_sectoriel` |
| 1 | `parabole_fh` |
| 2 | `antenne_omnidirectionnelle` |

Le dataset V9 comprend **777 images annotées** :

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Train | 577 | 2 775 | 1 175 | 620 |
| Valid | 100 | 385 | 228 | 78 |
| Test | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

**Archives sur Google Drive (accès limité)**

- [Dataset V9 complet — train, valid et test](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk)
- [Dataset TEST V9 — 100 images et leurs annotations](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk)

Ces archives ne sont pas incluses dans le dépôt public. Leur consultation nécessite une autorisation Google Drive. Les droits de redistribution des photographies doivent être respectés.

La méthode d'annotation et les précautions sur les données sont détaillées dans [la documentation](documentation/sources_et_annotation.md).

## Résultats

Les deux modèles ont été évalués sur **100 images de test annotées**, avec une taille d'entrée de 640 pixels.

| Indicateur | YOLOv8n | YOLOv8s |
|---|---:|---:|
| Précision | 77,69 % | 75,95 % |
| Rappel | 59,93 % | 64,24 % |
| mAP50 | 64,90 % | 66,04 % |
| mAP50-95 | 42,67 % | 44,44 % |
| Taille des poids | 6,19 Mio | 21,46 Mio |

YOLOv8s obtient un meilleur rappel et une mAP légèrement plus élevée. YOLOv8n est plus léger et plus rapide à l'inférence. Les antennes OMNI restent les plus difficiles à détecter, avec un rappel proche de 34 %.

Les tableaux, les quatre graphiques actualisés et les **matrices de confusion (brutes et normalisées)** des deux modèles sont disponibles dans le dossier [`resultats/`](resultats/). La dernière réévaluation TEST V9 a été effectuée le 24 décembre 2026. Les temps CPU mesurés étaient de **162,98 ms/image pour YOLOv8n** et **428,90 ms/image pour YOLOv8s** ; ils varient selon la machine.

## Contenu du dépôt

| Dossier | Contenu |
|---|---|
| [`modeles/`](modeles/) | Poids finaux des deux modèles (`.pt`) |
| [`notebooks/`](notebooks/) | Entraînement, comparaison et démonstration |
| [`resultats/`](resultats/) | Résultats CSV et graphiques |
| [`code_source/`](code_source/) | Scripts Python |
| [`documentation/`](documentation/) | Méthode d'annotation et provenance des données |

Les quatre notebooks sont :

| Notebook | Ouvrir dans Colab |
|---|---|
| [01 — Entraînement YOLOv8s](notebooks/01_Entrainement_YOLOv8s.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/01_Entrainement_YOLOv8s.ipynb) |
| [02 — Entraînement YOLOv8n](notebooks/02_Entrainement_YOLOv8n_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/02_Entrainement_YOLOv8n_V9.ipynb) |
| [03 — Comparaison YOLOv8n / YOLOv8s](notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) |
| [04 — Démonstration et comptage](notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) |

Les notebooks 01 et 02 présentent les paramètres d'entraînement retrouvés dans les checkpoints. Par défaut, ils vérifient les modèles déjà entraînés, sans lancer de nouveau calcul. La reproduction d'un entraînement nécessite le dataset complet et l'activation explicite de cette option.

Pour **recalculer les métriques**, ouvrir le notebook 03, mettre `RECALCULER_TEST = True` et importer `TEST_V9.zip`. Sans cette archive, le notebook affiche les résultats enregistrés.

## Exécution sur PC

Après avoir téléchargé ou cloné le dépôt :

```bash
pip install -r requirements.txt
python code_source/demo_compare.py --source "photo.jpg" --model both
```

Les images annotées et le fichier `comptage_antennes.csv` sont enregistrés dans `resultats/demonstration/`.

## Limites

Le comptage porte sur les antennes **détectées par les modèles**. Des objets peuvent être manqués ou détectés à tort, notamment les petites antennes OMNI. Certaines images peuvent également représenter des sites similaires entre les différentes parties du dataset ; une évaluation sur de nouveaux sites serait utile.

**Outils :** Python, Ultralytics YOLOv8, Roboflow et Google Colab.

Documentation YOLO : https://docs.ultralytics.com/

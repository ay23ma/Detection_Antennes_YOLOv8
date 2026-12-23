# Détection et classification des antennes — YOLOv8 V9

## 🚀 Démonstration facile (sans Google Drive)

**Pour tester le projet, il n'est pas nécessaire d'entraîner les modèles ni de télécharger le dataset.**

1. Ouvrir le [notebook de démonstration](https://github.com/ay23ma/Detection_Antennes_YOLOv8/blob/finalisation-v9-demo-comparaison/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) dans Google Colab (via le bouton *Open in Colab* s'il est proposé, ou en important le fichier `.ipynb`).
2. Cliquer sur **Exécution → Tout exécuter**. Le notebook récupère automatiquement `yolov8n_best.pt` et `yolov8s_best.pt` depuis ce dépôt GitHub, sans accès à Google Drive.
3. Sélectionner une ou plusieurs photographies d'antennes quand Colab le demande. Les détections, le comptage des trois classes, le CSV et un ZIP téléchargeable sont produits automatiquement.

**Remarque :** les tableaux d'évaluation et graphiques sont dans `results/`. Pour recalculer la précision, le rappel et le mAP sur les 100 images TEST, il faut également les images et annotations du jeu de test, non publiées dans ce dépôt.

---


Mini-projet de Vision par Ordinateur — Sujet 3.  
**Auteur : Aymane ESSAADANI**  
Modèles : **YOLOv8n V9** et **YOLOv8s V9**.

## Fonctionnalités

- Détection des antennes-panneaux sectorielles (classe 0), paraboles FH (classe 1) et antennes omnidirectionnelles (classe 2).
- Comptage automatique par type à partir d'une image ou d'un dossier.
- Comparaison visuelle de deux modèles entraînés ; images annotées et export CSV.
- Fine-tuning et évaluation par précision, rappel, mAP50, mAP50-95 et matrices de confusion.

## Installation

Prévoir un Python compatible avec Ultralytics (par exemple Python 3.10+), puis exécuter :

```bash
python -m pip install -r requirements.txt
```

Placer **les poids réellement entraînés** dans `models/` :

- `models/yolov8n_best.pt` : poids `best.pt` issus du ZIP Kaggle `YOLOv8n_V9_COMPLET_FINAL.zip` (≈ 6,19 Mo).
- `models/yolov8s_best.pt` : poids `best.pt` du dossier Colab `YOLOv8s_V9/run_20261219_143342/` (≈ 21,46 Mo).

**Les poids ne sont pas encore ajoutés dans cette branche.** La création du dépôt ne remplace pas leur transfert depuis Drive.

## Démonstration

Sur une seule photographie :

```bash
python src/demo_compare.py --source "chemin/vers/test4.jfif" --model both --conf 0.25
```

Sur tout un dossier d'images :

```bash
python src/demo_compare.py --source "chemin/vers/photos" --model both --imgsz 640 --device cpu
```

Utiliser `--model n` pour YOLOv8n seul ou `--model s` pour YOLOv8s seul.

Les résultats sont produits dans `results/demonstration/` : images annotées, comparaisons côte à côte et `comptage_antennes.csv`. Les comptes sont les **prédictions** et non des annotations réelles certifiées.

Les anciens scripts `src/count_antennas.py` et `src/train.py` restent conservés.

## Jeu de données V9 corrigé

| Partition | Images | Panneaux | Paraboles | OMNI |
| --- | ---: | ---: | ---: | ---: |
| TRAIN | 577 | 2 775 | 1 175 | 620 |
| VALID | 100 | 385 | 228 | 78 |
| TEST | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

Les annotations suivent le format YOLO (identifiant de classe et coordonnées de boîte normalisées). Le dataset complet n'est pas publié ici.

## Comparaison finale — 100 images TEST, CPU Colab, imgsz=640

| Métrique | YOLOv8n | YOLOv8s |
| --- | ---: | ---: |
| Précision | 77,69 % | 75,95 % |
| Rappel | 59,93 % | 64,24 % |
| mAP50 | 64,90 % | 66,04 % |
| mAP50-95 | 42,67 % | 44,44 % |
| Inférence CPU | 223,05 ms/image | 617,40 ms/image |
| Taille des poids | 6,19 Mo | 21,46 Mo |

Les tableaux complets sont dans `results/comparaison_globale.csv` et `results/comparaison_par_classe.csv`. Ajouter les **graphes réels** obtenus sur Colab avant la remise.

**Interprétation :** YOLOv8s a un meilleur rappel et une mAP légèrement meilleure, tandis que YOLOv8n est plus compact et plus rapide sur le CPU mesuré. La détection des OMNI reste difficile (rappel d'environ 34 %).

**Limites :** photographies probablement issues d'un même site présentes dans plusieurs partitions ; cette dépendance peut surestimer la généralisation. Les cas de contre-jour, de petite taille et d'occlusion restent problématiques.

## Documentation et sources

Compléter `docs/sources_et_annotation.md` avec les références exactes du jeu de données, les licences des photos et le protocole détaillé d'annotation. N'importer dans `examples/` que des images autorisées à être redistribuées. Les notebooks Colab et Kaggle peuvent être ajoutés après vérification des chemins et données sensibles.

Documentation logicielle : https://docs.ultralytics.com/

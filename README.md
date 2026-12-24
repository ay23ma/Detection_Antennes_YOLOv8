# Détection et classification automatiques des antennes — YOLOv8 V9

Mini-projet du module **Vision par Ordinateur** — Sujet 3, par **Aymane ESSAADANI**.

## Démarrer en trois étapes (sans Google Drive)

1. Ouvrir le [notebook 04 : Démonstration](notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) dans **Google Colab** (télécharger le fichier `.ipynb` et l'importer si nécessaire).
2. Cliquer sur **Exécution → Tout exécuter**. Les deux modèles entraînés sont téléchargés automatiquement depuis `models/` sur GitHub.
3. Sélectionner une ou plusieurs photographies : le notebook affiche les résultats YOLOv8n / YOLOv8s, calcule le comptage par classe et propose de télécharger un ZIP contenant les images annotées et le CSV.

**Aucune connexion Google Drive, aucun dataset et aucun réentraînement ne sont requis pour cette démonstration.**

## Organisation du dépôt

| Élément | Contenu |
|---|---|
| [`models/`](models/) | `yolov8n_best.pt` et `yolov8s_best.pt`, modèles V9 déjà entraînés |
| [`notebooks/01_Entrainement_YOLOv8s.ipynb`](notebooks/01_Entrainement_YOLOv8s.ipynb) | Vérifier le checkpoint YOLOv8s, documenter le fine-tuning ; entraînement désactivé |
| [`notebooks/02_Entrainement_YOLOv8n_V9.ipynb`](notebooks/02_Entrainement_YOLOv8n_V9.ipynb) | Vérifier le checkpoint YOLOv8n, documenter le fine-tuning ; entraînement désactivé |
| [`notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb`](notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb) | Consulter les métriques et figures ; recalcul sur TEST facultatif |
| [`notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb`](notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) | Détecter et compter les antennes sur des images personnelles |
| [`results/`](results/) | Deux CSV et quatre graphiques finaux publiés |
| [`src/`](src/) | Scripts Python de démonstration / comptage / entraînement |
| [`docs/`](docs/) | Sources, annotations et limites du dataset — documentation à compléter |
| [`examples/`](examples/) | Emplacement prévu pour images publiables sous licence appropriée |

Les notebooks **01–04** se chargent depuis GitHub sans connexion à Google Drive. Les notebooks **01 et 02** sont des **procédures V9 reconstruites à partir des paramètres connus** : ils ne constituent pas le journal historique intégral des entraînements Kaggle/Colab.

## Classes et dataset V9 corrigé

- Classe **0** : `panneau_sectoriel`
- Classe **1** : `parabole_fh`
- Classe **2** : `antenne_omnidirectionnelle`

| Partition | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| TRAIN | 577 | 2 775 | 1 175 | 620 |
| VALID | 100 | 385 | 228 | 78 |
| TEST | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

### Accès au dataset annoté (Google Drive — accès limité)

- [**Dataset V9 complet — TRAIN / VALID / TEST (ZIP, ~535 Mo)**](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk)
- [**Partition TEST V9 — 100 images et leurs annotations (ZIP, ~121 Mo)**](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk)

**Accès restreint :** ces liens renvoient à des fichiers privés. L'enseignant doit être autorisé individuellement sur Google Drive pour les ouvrir ; les liens seuls ne donnent pas accès aux données. Les permissions Google Drive n'ont pas été changées. Vérifier les licences et autorisations des images avant tout partage.

**Pour reproduire les résultats :** télécharger `TEST_V9.zip`, ouvrir le [notebook 03](notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V9.ipynb), activer `RECALCULER_TEST = True`, puis importer l'archive. Pour reproduire un entraînement, utiliser l'archive complète avec le notebook 01 ou 02, activer `CHARGER_DATASET = True` et, seulement si souhaité, `REFAIRE_ENTRAINEMENT = True`.

Le dataset complet et ses annotations **ne sont pas publiés dans ce dépôt**. Pour réentraîner un modèle, il faut fournir l'archive complète ; pour recalculer les métriques de TEST dans le notebook 03, il faut importer le ZIP contenant **`test/images/` et `test/labels/`** (100 images et 100 fichiers d'annotation). Ces données doivent être fournies avec autorisation de redistribution et sources documentées. Le notebook 03 peut **afficher les résultats déjà publiés** même sans dataset.

## Résultats comparatifs — TEST 100 images, imgsz=640, CPU Colab

| Indicateur | YOLOv8n | YOLOv8s |
|---|---:|---:|
| Précision (%) | 77,69 | 75,95 |
| Rappel (%) | 59,93 | 64,24 |
| mAP50 (%) | 64,90 | 66,04 |
| mAP50-95 (%) | 42,67 | 44,44 |
| Vitesse CPU historique (ms/image) | 223,05 | 617,40 |
| Taille poids (Mio) | 6,19 | 21,46 |

Les **quatre graphiques** et les **deux CSV détaillés** sont consultables dans [`results/`](results/). Sur une autre session Colab CPU, les vitesses étaient respectivement 122,33 et 337,23 ms/image, tandis que les métriques de détection étaient identiques. Les temps CPU varient donc avec le matériel et les conditions d'exécution.

**Interprétation :** YOLOv8s obtient un rappel et une mAP légèrement plus élevés, tandis que YOLOv8n est plus léger et plus rapide. Les antennes OMNI sont les plus difficiles à détecter (rappel autour de 34 %).

**Limite méthodologique importante :** malgré une séparation en images TRAIN / VALID / TEST, certaines photographies peuvent provenir des mêmes sites physiques ; les scores de TEST peuvent donc surestimer la généralisation à des pylônes entièrement nouveaux.

## Utilisation locale sur PC

Cloner ou télécharger le dépôt, puis dans son dossier racine :

```bash
python -m pip install -r requirements.txt
python src/demo_compare.py --source "chemin/vers/photo.jpg" --model both
```

Les fichiers `models/yolov8n_best.pt` et `models/yolov8s_best.pt` sont déjà inclus sur cette branche ; aucune extraction de ZIP Kaggle/Drive n'est nécessaire. Les images annotées et `comptage_antennes.csv` seront enregistrés dans `results/demonstration/`.

## Documentation, licences et références

La provenance précise des photos, les modalités d'annotation et les éventuelles images synthétiques doivent encore être détaillées dans [`docs/sources_et_annotation.md`](docs/sources_et_annotation.md). Ne pas publier d'images sans vérifier la licence ou l'autorisation correspondante.

Documentation du framework : https://docs.ultralytics.com/

> Remarque : les images détectées par le programme contiennent des **prédictions**, pas nécessairement toutes les antennes réelles. Les métriques quantitatives requièrent le dataset TEST annoté.

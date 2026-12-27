# Dataset et annotation des antennes

## Origine des images

J’ai photographié des antennes avec mon téléphone depuis l’espace public. Pour compléter ces photos, j’ai aussi cherché des images sur Internet, notamment avec Google Images. J’ai ensuite regroupé les images dans **Roboflow** pour les annoter.

<details>
<summary>Sources et références retrouvées</summary>

- [Export Roboflow du projet, version 1](https://app.roboflow.com/essaadani-esaad/telecom-attennadetection-lubgs/1) — L’export initial contient 2 216 images et utilise des classes différentes de celles de V9.
- [Roboflow Universe, telecom attennadetection, version 2](https://universe.roboflow.com/project-umuvo/telecom-attennadetection/dataset/2) — Ce projet public porte le même nom et compte aussi 2 216 images.
- [Gudella, Transmitter, Depositphotos nº 2909855](https://depositphotos.com/photo/transmitter-2909855.html) — Cette photo faisait partie des images collectées pour les OMNI.

</details>

## Annotation manuelle dans Roboflow

J’ai tracé un rectangle autour de chaque antenne identifiable, puis j’ai choisi sa classe dans Roboflow. Même si deux antennes sont côte à côte, chacune a son propre rectangle. Les rectangles peuvent donc se chevaucher.

| ID | Classe |
|---|---|
| 0 | `panneau_sectoriel` |
| 1 | `parabole_fh` |
| 2 | `antenne_omnidirectionnelle` |

Les antennes omnidirectionnelles (OMNI) demandent plus d’attention. Sur une photo prise de loin, leur tige fine peut ressembler à un mât ou à un paratonnerre.

Après vérification, j’ai exporté les annotations au format **YOLO**. Chaque photo a un fichier `.txt` avec une ligne par antenne.

```text
id_classe x_centre y_centre largeur hauteur
```

Le premier nombre indique le type d’antenne. Les quatre autres donnent la position du centre du rectangle, sa largeur et sa hauteur. Ces valeurs sont comprises entre 0 et 1. Par exemple, `x_centre = 0.5` signifie que le centre du rectangle est à mi-largeur de la photo.

## Répartition du dataset V9

La version V9 contient **777 images et 5 966 antennes annotées**.

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Train | 577 | 2 775 | 1 175 | 620 |
| Valid | 100 | 385 | 228 | 78 |
| Test | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

Chaque ensemble contient les photos dans `images/` et les annotations dans `labels/`.

## Évaluation finale sur V10

Les modèles conservent les poids appris sur V9. Le test V10 réunit 30 images du test V9 et 70 photos issues de [Depositphotos](https://depositphotos.com/). Les noms des nouveaux fichiers contiennent les identifiants des photos. Les annotations ont été revues visuellement. Les deux tests partagent donc des images et les comptages peuvent différer après révision.

| Images | Panneaux | Paraboles FH | OMNI | Total des annotations |
|---:|---:|---:|---:|---:|
| 100 | 515 | 351 | 57 | 923 |

Les 577 images d’entraînement servent à apprendre à reconnaître les antennes. Les 100 images de validation permettent de suivre les progrès des modèles pendant l’entraînement.

La précision, le rappel et la mAP sont calculés sur les **100 images de test annotées**. Les photos externes du notebook de démonstration servent à visualiser les détections et le comptage. Sans annotations, on ne peut pas mesurer leur exactitude.

Les OMNI obtiennent l’AP50 la plus faible des trois classes, avec 50,7 % pour YOLOv8n et 49,1 % pour YOLOv8s. Des sites similaires peuvent aussi apparaître dans plusieurs ensembles. Les résultats pourraient donc être différents sur des sites entièrement nouveaux.

## Accès aux données

Pour reproduire les résultats publiés, télécharger [TEST V10 • 100 images et 923 annotations](https://drive.google.com/file/d/1jpk2tWWqqXlS7-zDG21OBUrEmiVFvS_b/view) avec le compte autorisé, puis importer ce ZIP à l’étape 4 du notebook 03.

Le [dataset V9 complet](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk) et le [test initial V9](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk) sont conservés sur Google Drive avec un accès limité.

# Dataset et annotation des antennes

## Origine des images

J’ai photographié des antennes avec mon téléphone depuis l’espace public. Pour compléter ces photos, j’ai aussi cherché des images sur Internet, notamment avec Google Images. J’ai ensuite regroupé les images dans **Roboflow** pour les annoter.

Les fichiers ont été renommés pendant la préparation du jeu de données. Je n’ai donc pas pu retrouver la source de chaque image de la version finale V9.

<details>
<summary>Sources et références retrouvées</summary>

- [Export Roboflow du projet, version 1](https://app.roboflow.com/essaadani-esaad/telecom-attennadetection-lubgs/1) — L’export initial contient 2 216 images et utilise des classes différentes de celles de V9. L’accès peut être limité.
- [Roboflow Universe, telecom attennadetection, version 2](https://universe.roboflow.com/project-umuvo/telecom-attennadetection/dataset/2) — Ce projet public porte le même nom et compte aussi 2 216 images. Son utilisation dans V9 reste à confirmer.
- [Gudella, Transmitter, Depositphotos nº 2909855](https://depositphotos.com/photo/transmitter-2909855.html) — Cette photo faisait partie des images collectées pour les OMNI. Sa présence dans V9 reste à confirmer.
- Deux fichiers portent les références Fotolia **14261044** et **66172415**. Leurs pages d’origine restent à retrouver.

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

## Évaluation

Les 577 images d’entraînement servent à apprendre à reconnaître les antennes. Les 100 images de validation permettent de suivre les progrès des modèles pendant l’entraînement.

La précision, le rappel et la mAP sont calculés sur les **100 images de test annotées**. Les photos externes du notebook de démonstration servent à visualiser les détections et le comptage. Sans annotations, on ne peut pas mesurer leur exactitude.

Les deux modèles retrouvent environ une OMNI sur trois. Des sites similaires peuvent aussi apparaître dans plusieurs ensembles. Les résultats pourraient donc être différents sur des sites entièrement nouveaux.

## Accès aux données

Le [dataset V9 complet](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk) et le [dataset TEST](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk) sont conservés sur Google Drive avec un accès limité.

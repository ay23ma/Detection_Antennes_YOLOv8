# Dataset et annotation des antennes

## Origine des images

Les photographies utilisées pour ce projet proviennent de prises de vue au téléphone et d'images recherchées sur Internet, notamment avec Google Images. Les images ont été rassemblées et annotées dans **Roboflow**.

### Sources retrouvées et limites de traçabilité

Google Images a servi à rechercher des photos. Les références ci-dessous distinguent les jeux de données et les images retrouvées dans les lots de collecte. Le renommage des fichiers ne permet pas de rattacher chaque original à une image précise de V9.

| Référence | Élément vérifié | Limite |
|---|---|---|
| [Export Roboflow du projet, version 1](https://app.roboflow.com/essaadani-esaad/telecom-attennadetection-lubgs/1) | Le fichier `data.yaml` de l’export initial donne cette adresse. Le fichier `README.roboflow.txt` indique 2 216 images. | Accès potentiellement restreint. Les classes initiales diffèrent de celles de V9. |
| [Roboflow Universe, telecom attennadetection, version 2](https://universe.roboflow.com/project-umuvo/telecom-attennadetection/dataset/2) | Le projet public porte le même nom et compte également 2 216 images. | Piste de provenance. Ces correspondances ne prouvent pas que tous les fichiers proviennent de cette version. |
| [Gudella, Transmitter, Depositphotos nº 2909855](https://depositphotos.com/photo/transmitter-2909855.html) | Le nom `depositphotos_2909855-stock-photo-transmitter.jpg` du lot de collecte OMNI contient le même titre et le même identifiant que la fiche de la photo. | Présence dans la collecte confirmée. Inclusion finale dans V9 non établie. |

Deux autres fichiers du lot OMNI portent les références Fotolia **14261044** et **66172415**. Leurs pages originales restent à confirmer. Les images dont les noms sont génériques, comme `images (1).jfif`, ne peuvent pas être attribuées à un auteur sur cette seule base.

## Annotation manuelle dans Roboflow

Le repérage des antennes a été réalisé manuellement sur les photographies.

Pour chaque antenne identifiable, un **rectangle de délimitation** (bounding box) a été tracé dans Roboflow. Le rectangle indique la position de l'antenne dans l'image ; il ne signifie pas que la photo a été découpée. Chaque rectangle a reçu l'une des trois classes :

| ID | Classe |
|---|---|
| 0 | `panneau_sectoriel` |
| 1 | `parabole_fh` |
| 2 | `antenne_omnidirectionnelle` |

Les antennes proches sont annotées séparément, même lorsque les rectangles se chevauchent. Les antennes OMNI fines ou éloignées demandent une attention particulière afin de les distinguer des mâts et des paratonnerres.

Après l'annotation, Roboflow a permis d'exporter les données au format **YOLO**. Chaque image possède un fichier `.txt` contenant une ligne pour chaque antenne :

```text
id_classe x_centre y_centre largeur hauteur
```

Les quatre coordonnées sont normalisées entre 0 et 1. Ce format permet d'utiliser les images pour l'entraînement, la validation et le test.

## Répartition du dataset V9

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Train | 577 | 2 775 | 1 175 | 620 |
| Valid | 100 | 385 | 228 | 78 |
| Test | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

Chaque partie du dataset contient un dossier `images/` pour les images et un dossier `labels/` pour les annotations.

## Évaluation

Les résultats de précision, de rappel et de mAP ont été calculés sur les **100 images annotées du dossier test**.

Les photographies externes utilisées dans le notebook de démonstration servent à observer les prédictions et le comptage. Sans annotations de référence, elles ne permettent pas de calculer les mêmes indicateurs.

La détection des petites antennes OMNI reste difficile, avec un rappel voisin de 34 %. Certaines images peuvent aussi représenter des sites similaires entre plusieurs partitions, ce qui limite la mesure de généralisation à des sites entièrement nouveaux.

## Accès aux données

Le [dataset V9 complet](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk) et le [dataset TEST](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk) sont conservés sur Google Drive avec un accès limité.


# Dataset et annotation des antennes

## Origine des images

Les photographies utilisées pour ce projet proviennent de prises de vue au téléphone et d'images recherchées sur Internet, notamment avec Google Images. Les images ont été rassemblées et annotées dans **Roboflow**.

Les sources originales des photos trouvées sur Internet et leurs conditions d'utilisation doivent être vérifiées avant toute redistribution. Google Images est un moteur de recherche et non une licence d'utilisation.

Des images synthétiques ont également servi à enrichir les données pendant le développement. Leur proportion dans la version finale V9 n'a pas été établie avec précision et ne peut donc pas être chiffrée ici.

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

Chaque partition contient deux dossiers : `images/` et `labels/`. La version V9 a été vérifiée en contrôlant la correspondance des fichiers et le nombre d'annotations par classe.

## Évaluation

Les résultats de précision, de rappel et de mAP ont été calculés sur les **100 images annotées du dossier test**.

Les photographies externes utilisées dans le notebook de démonstration servent à observer les prédictions et le comptage. Sans annotations de référence, elles ne permettent pas de calculer les mêmes indicateurs.

La détection des petites antennes OMNI reste difficile, avec un rappel voisin de 34 %. Certaines images peuvent aussi représenter des sites similaires entre plusieurs partitions, ce qui limite la mesure de généralisation à des sites entièrement nouveaux.

## Accès aux données

Le [dataset V9 complet](https://drive.google.com/file/d/1A3Grm9tvxHZXyWI3GbYCkI4GU7Q_KAvO/view?usp=drivesdk) et le [dataset TEST](https://drive.google.com/file/d/1VouN0h4ofD8y6C9eCK4eCOrRGywCxSrh/view?usp=drivesdk) sont conservés sur Google Drive avec un accès limité.

Les images ne sont pas publiées dans ce dépôt GitHub. Leur partage doit respecter les autorisations des sources originales.

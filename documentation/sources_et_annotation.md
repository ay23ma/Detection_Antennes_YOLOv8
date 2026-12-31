# Dataset et annotation des antennes

## Origine des images

J’ai photographié des antennes avec mon téléphone depuis l’espace public. Pour compléter ces photos, j’ai aussi cherché des images sur Internet, notamment avec Google Images. J’ai ensuite regroupé les images dans **Roboflow** pour les annoter.

<details>
<summary>Sources et références retrouvées</summary>

- [Export Roboflow du projet, version 1](https://app.roboflow.com/essaadani-esaad/telecom-attennadetection-lubgs/1) : L’export initial contient 2 216 images et utilise des classes différentes de celles de V9.
- [Roboflow Universe, telecom attennadetection, version 2](https://universe.roboflow.com/project-umuvo/telecom-attennadetection/dataset/2) : Ce projet public porte le même nom et compte aussi 2 216 images.
- [Gudella, Transmitter, Depositphotos nº 2909855](https://depositphotos.com/photo/transmitter-2909855.html) : Cette photo faisait partie des images collectées pour les OMNI.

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

## Répartition des données

| Partie | Images | Panneaux | Paraboles FH | OMNI |
|---|---:|---:|---:|---:|
| Entraînement V9 | 577 | 2 775 | 1 175 | 620 |
| Validation V9 | 100 | 385 | 228 | 78 |
| Test V10 | 100 | 515 | 351 | 57 |
| **Total** | **777** | **3 675** | **1 754** | **755** |

Les 577 images d’entraînement servent à apprendre à reconnaître les antennes. Les 100 images de validation permettent de suivre les progrès pendant l’entraînement. Chaque ensemble contient les photos dans `images/` et les annotations dans `labels/`.

## Évaluation sur le test V10

Le notebook 03 compare les deux modèles sur **100 images et 923 antennes annotées**. Pour chaque modèle, la précision, le rappel et la matrice utilisent le seuil qui maximise le score F1 moyen lissé. La mAP tient compte de plusieurs seuils de confiance.

Les OMNI ont l’AP50 la plus faible, avec 50,7 % pour YOLOv8n et 49,1 % pour YOLOv8s. Sur 57 OMNI, les modèles en reconnaissent respectivement 30 et 27. [Voir le détail des erreurs](augmentations_et_erreurs.md#résultats-des-omni-sur-le-test-v10).

Le notebook 04 illustre la détection et le comptage sur des photos sans annotations de référence. Le notebook 05 compare les images de test aux photos d’entraînement et de validation pour repérer les doublons et les images similaires. Des vues différentes d’un même site peuvent échapper à ce contrôle.

## Accès aux données

Le [notebook 03](../notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb) affiche directement les résultats publiés. Pour les recalculer, télécharger [TEST V10](https://drive.google.com/file/d/1s0wqj6BDekqMTfwB-j2oTqpynBGOpb--/view) avec le compte autorisé, activer `RECALCULER_TEST` à l’étape 1 et importer le ZIP à l’étape 4.

Les [données d’entraînement et de validation](https://drive.google.com/file/d/10WwKfxgJ3UUg6wiyK3HfmC2g9EnQxbKb/view?usp=drivesdk) servent aux notebooks 01, 02 et 05.

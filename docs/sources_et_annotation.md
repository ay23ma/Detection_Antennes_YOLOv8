# Sources et protocole d'annotation (à compléter avant remise)

## Dataset V9 corrigé

| Partition | Images | Panneaux | Paraboles FH | Antennes OMNI |
|---|---:|---:|---:|---:|
| TRAIN | 577 | 2775 | 1175 | 620 |
| VALID | 100 | 385 | 228 | 78 |
| TEST | 100 | 416 | 212 | 77 |

Format d'annotation : YOLO (id_classe, x_centre, y_centre, largeur, hauteur), coordonnées normalisées.

Règles appliquées au projet : un cadre par antenne identifiable, classes 0=panneau_sectoriel, 1=parabole_fh, 2=antenne_omnidirectionnelle, chevauchements autorisés. Les objets ambigus tels que mâts, tubes et paratonnerres nécessitent un contrôle visuel.

## Sources photographiques (à renseigner)

Ajouter la liste précise des sources réelles (photos personnelles si elles existent, jeux Roboflow, sources publiques, images synthétiques s'il y en a) et leurs licences. Ne publier que des photographies autorisées à être redistribuées.

## Augmentation de données

Décrire les augmentations réellement appliquées lors du fine-tuning. Les variations HSV, changements d'échelle, translations et mosaïques ne garantissent pas la simulation fidèle d'un contre-jour ; documenter cette limite.

## Limites identifiées

Rappel faible sur OMNI (environ 34 %). Certaines photographies semblent représenter des mêmes sites sous plusieurs angles dans TRAIN et TEST : risque d'optimisme des métriques sur des sites jamais vus.

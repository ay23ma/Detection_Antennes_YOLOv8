# Provenance des images et protocole d'annotation — dataset V9

## 1. Présentation du dataset

Ce projet porte sur la détection et le comptage de trois types d'antennes de télécommunications au moyen de YOLOv8n et YOLOv8s.

| Partition | Images | Panneaux sectoriels | Paraboles FH | Antennes OMNI |
|---|---:|---:|---:|---:|
| TRAIN | 577 | 2 775 | 1 175 | 620 |
| VALID | 100 | 385 | 228 | 78 |
| TEST | 100 | 416 | 212 | 77 |
| **Total** | **777** | **3 576** | **1 615** | **775** |

## 2. Origine des images

Le jeu de données a été constitué et enrichi à partir de plusieurs catégories d'images :

- **Images recherchées sur Internet** : photographies d'antennes trouvées à l'aide de Google Images. Google Images sert de moteur de recherche, et **non de source de licence** ; les sites d'origine et leurs conditions d'utilisation doivent être documentés avant toute redistribution.
- **Photographies prises avec un téléphone** : images de pylônes et d'antennes acquises par prise de vue. La propriété et l'autorisation de partage de chaque image doivent être vérifiées.
- **Roboflow** : plateforme utilisée pour organiser et annoter des images et préparer des données au format YOLO. L'utilisation de Roboflow pour annoter une image ne change pas la licence de sa source originale.
- **Enrichissements synthétiques au cours du développement** : des images synthétiques ont aussi été utilisées lors des itérations de constitution du dataset. Leur nombre et leur part exacte dans la version V9 finale ne sont pas établis dans ce document et doivent être vérifiés avant toute affirmation chiffrée.

Les liens vers les sources originales et licences individuelles n'ont pas encore été inventoriés ; la provenance détaillée **reste à compléter**. Le dataset complet n'est donc pas distribué publiquement dans le dépôt.

## 3. Annotation des antennes

Les images ont été annotées dans Roboflow, puis préparées au format attendu par YOLO.

**Classes :**
- `0` : `panneau_sectoriel`
- `1` : `parabole_fh`
- `2` : `antenne_omnidirectionnelle`

Chaque ligne d'un fichier `.txt` YOLO contient :

```text
id_classe x_centre y_centre largeur hauteur
```

Les quatre coordonnées de la boîte sont normalisées entre 0 et 1. Un cadre est prévu par antenne identifiable ; plusieurs antennes proches peuvent avoir des cadres qui se chevauchent. Une attention particulière est apportée aux OMNI fines ou éloignées afin de ne pas les confondre avec un mât, un support tubulaire ou un paratonnerre.

## 4. Préparation et vérification

Le dataset final V9 comporte trois partitions : TRAIN, VALID et TEST. Les vérifications réalisées comprennent la correspondance entre noms de fichiers image et annotation, la vérification des identifiants des trois classes, ainsi que le comptage des objets annotés par partition.

Des opérations d'augmentation visuelle ont été étudiées pour varier les conditions d'apparence des antennes (éclairage, arrière-plan, échelle et distance apparente). Les hyperparamètres précis de chaque opération doivent être vérifiés dans les journaux d'entraînement avant d'en faire une description exhaustive. Une transformation d'image ne garantit pas la reproduction physique d'un contre-jour réel.

## 5. Évaluation et limites

Les mesures quantitatives ont été obtenues sur les **100 images de TEST annotées**. Les images externes non annotées utilisées pour la démonstration permettent de visualiser la détection et le comptage, mais pas de calculer la précision ou le mAP sans annotations de référence.

Le rappel des antennes OMNI reste faible (autour de 34 %). Des images d'un même site ou de sites très similaires peuvent apparaître dans plusieurs partitions ; cela peut rendre l'estimation de généralisation optimiste.

## 6. Redistribution et points à compléter

Avant de publier des images ou de partager l'archive `TEST_V9.zip` par un lien public, il faut :

1. Identifier, pour les photographies trouvées sur Internet, la page d'origine et les droits de réutilisation.
2. Confirmer l'autorisation de redistribution des photographies prises au téléphone.
3. Identifier la provenance des données synthétiques qui seraient présentes dans V9 finale.
4. Conserver une trace des éventuelles restrictions de publication et du protocole d'annotation.

**À ce stade, seuls les modèles entraînés, les résultats agrégés et le code sont publiés ; les photographies du dataset ne sont pas incluses dans ce dépôt.**

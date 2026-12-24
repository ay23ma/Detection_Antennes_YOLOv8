# Images de démonstration

Le dossier [`images/`](images/) contient **10 photographies** (`test1.jpg` à `test10.jpg`) permettant de tester la détection et le comptage des antennes.

Les images présentent des panneaux sectoriels, des paraboles FH et des antennes omnidirectionnelles, parfois sur un même pylône.

## Utilisation

1. Ouvrir le [notebook 04 dans Colab](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb).
2. Cliquer sur **Exécution → Tout exécuter**.
3. Dans l'étape 3, laisser `SOURCE_IMAGES = "github"`.
4. Saisir les numéros des images à tester, par exemple `1,3,5`. Saisir `tous` ou appuyer sur Entrée pour toutes les images.

Il est aussi possible de tester des photos personnelles avec `SOURCE_IMAGES = "pc"`.

Ces images servent à illustrer les prédictions. Elles ne sont pas accompagnées d'annotations de référence et **ne permettent pas de recalculer les métriques de précision ou de mAP**. La redistribution de photographies doit respecter les droits de leurs auteurs.

# Images de démonstration

Le dossier [`images/`](images/) propose **10 photos externes** (`test1.jpg` à `test10.jpg`) pour essayer la détection et le comptage des antennes. Les métriques du projet sont calculées sur les 100 images annotées du test V10.

Ces exemples sont facultatifs. Vous pouvez aussi importer vos propres photos depuis votre ordinateur.

## Utilisation

1. Ouvrir le [notebook 04 dans Colab](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb).
2. Cliquer sur **Exécution → Tout exécuter**.
3. À l’étape 3 du notebook, choisir la source des images à tester en saisissant `1` ou `2`.

   - **1 : Images GitHub**  
     Le notebook affiche la liste numérotée des photos du dossier [`exemples/images`](images/). Saisir les numéros des photos à tester, par exemple `1,3,5`, ou `tous` pour les tester toutes.
   - **2 : Images depuis le PC**  
     Sélectionner une ou plusieurs photos directement sur l’ordinateur.

Les 10 photos proposées ne sont pas annotées. La précision, le rappel et la mAP sont calculés sur les 100 images annotées du test V10 pour l’évaluation finale.

# Notebooks

Les cinq notebooks du projet peuvent être ouverts directement dans Google Colab, sans les télécharger.

| Notebook | Exécution dans Colab |
|---|---|
| 01 — Entraînement YOLOv8s | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/01_Entrainement_YOLOv8s.ipynb) |
| 02 — Entraînement YOLOv8n | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/02_Entrainement_YOLOv8n_V9.ipynb) |
| 03 — Comparaison des modèles | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/03_Comparaison_YOLOv8n_YOLOv8s_V10.ipynb) |
| 04 — Démonstration et comptage | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/04_Demonstration_Antennes_YOLOv8_V9.ipynb) |
| 05 — Vérification des images de test | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ay23ma/Detection_Antennes_YOLOv8/blob/main/notebooks/05_Verification_Independance_Dataset.ipynb) |

Pour tester une photo, ouvrir le **notebook 04**, puis choisir **Exécution → Tout exécuter**. Le notebook charge les modèles enregistrés dans [`modeles/`](../modeles/) et propose d'importer des images.

Les notebooks 01 et 02 vérifient les modèles déjà entraînés. Aucun nouvel entraînement n'est lancé par défaut. Le notebook **03** affiche ensemble les tableaux et les matrices du test V10 sans relancer l’évaluation. Pour les recalculer en un seul passage par modèle, activer `RECALCULER_TEST = True` à l’étape 1 et importer [TEST V10](https://drive.google.com/file/d/1jpk2tWWqqXlS7-zDG21OBUrEmiVFvS_b/view) à l’étape 4.

Le notebook **05** compare les 100 images de test V10 aux images d’entraînement et de validation V9 pour repérer les doublons et les photos très similaires.

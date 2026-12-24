# Modèles entraînés

Ce dossier contient les deux modèles finaux utilisés dans le projet.

| Fichier | Modèle | Taille |
|---|---|---:|
| `yolov8n_best.pt` | YOLOv8n | 6,19 Mio |
| `yolov8s_best.pt` | YOLOv8s | 21,46 Mio |

Les modèles détectent trois classes d'antennes : panneaux sectoriels, paraboles FH et antennes omnidirectionnelles.

Les fichiers `.pt` sont directement utilisables avec Ultralytics YOLO. Il n'est pas nécessaire de refaire l'entraînement pour lancer une détection.

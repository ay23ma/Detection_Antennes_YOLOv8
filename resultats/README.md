# Résultats — TEST V9

Ces résultats correspondent à la réévaluation du **24 décembre 2026**, réalisée sur 100 images TEST contenant 705 antennes annotées : 416 panneaux, 212 paraboles FH et 77 OMNI.

Les valeurs proviennent de l'archive `reevaluation2.zip` (Ultralytics 8.4.248, 640 pixels, CPU). Les fichiers SVG sont des représentations graphiques produites à partir des CSV de cette évaluation.

## Tableaux
- [Comparaison globale](comparaison_globale.csv)
- [Comparaison par classe](comparaison_par_classe.csv)
- [Matrice de confusion YOLOv8n — valeurs](matrice_confusion_YOLOv8n.csv)
- [Matrice de confusion YOLOv8s — valeurs](matrice_confusion_YOLOv8s.csv)

## Graphiques
- [Comparaison des performances](comparaison_performances.svg)
- [Rappel par classe](comparaison_rappel_classes.svg)
- [Vitesse d'inférence CPU](comparaison_vitesse_CPU.svg)
- [Taille des modèles](comparaison_taille_modeles.svg)

## Matrices de confusion
| Modèle | Brute | Normalisée |
|---|---|---|
| YOLOv8n | [Voir](confusion_YOLOv8n.svg) | [Voir](confusion_YOLOv8n_normalized.svg) |
| YOLOv8s | [Voir](confusion_YOLOv8s.svg) | [Voir](confusion_YOLOv8s_normalized.svg) |

Les lignes indiquent la **classe prédite** ; les colonnes indiquent la **classe réelle**. La catégorie « fond » correspond aux non-correspondances. Le seuil interne utilisé pour la matrice de confusion peut différer de celui des mesures globales. Les vitesses CPU dépendent de la machine utilisée.

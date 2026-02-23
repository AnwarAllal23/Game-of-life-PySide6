# Jeu de la Vie – Python / PySide6

Implémentation optimisée du **Jeu de la Vie de Conway** avec une interface interactive.

## Fonctionnalités
- Grille jusqu’à **500×500**
- Placement manuel des cellules
- Zoom / déplacement
- Simulation en temps réel (~20 ms)
- Affichage de la génération et de la population
- Optimisation par représentation sparse (`set`)

## Technologies
- Python 3
- PySide6 (Qt)
- QGraphicsView

## Lancer le projet
```bash
pip install -r requirements.txt
python src/main.py

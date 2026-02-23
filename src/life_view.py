# life_view.py

from PySide6.QtWidgets import QGraphicsView, QGraphicsScene, QGraphicsRectItem
from PySide6.QtGui import QColor, QBrush, QPen
from PySide6.QtCore import Qt, Signal

TAILLE_CELLULE = 10


class LifeView(QGraphicsView):
    # 🔔 Signal : clic sur une cellule
    cellule_cliquee = Signal(int, int)

    def __init__(self, nb_lignes, nb_colonnes):
        super().__init__()

        self.nb_lignes = nb_lignes
        self.nb_colonnes = nb_colonnes

        self.scene = QGraphicsScene()
        self.setScene(self.scene)

        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setBackgroundBrush(QColor("#1e1e1e"))

        self.rectangles = {}
        self._initialiser_grille()

    def _initialiser_grille(self):
        stylo = QPen(QColor(60, 60, 60))
        largeur = self.nb_colonnes * TAILLE_CELLULE
        hauteur = self.nb_lignes * TAILLE_CELLULE

        # Grille
        for c in range(self.nb_colonnes + 1):
            x = c * TAILLE_CELLULE
            self.scene.addLine(x, 0, x, hauteur, stylo)

        for l in range(self.nb_lignes + 1):
            y = l * TAILLE_CELLULE
            self.scene.addLine(0, y, largeur, y, stylo)

        # Rectangles
        for l in range(self.nb_lignes):
            for c in range(self.nb_colonnes):
                rect = QGraphicsRectItem(
                    c * TAILLE_CELLULE,
                    l * TAILLE_CELLULE,
                    TAILLE_CELLULE,
                    TAILLE_CELLULE
                )
                rect.setBrush(QBrush(QColor("#00ff88")))
                rect.setPen(Qt.NoPen)
                rect.setVisible(False)
                self.scene.addItem(rect)
                self.rectangles[(l, c)] = rect

        self.scene.setSceneRect(0, 0, largeur, hauteur)

    def mettre_a_jour(self, anciennes, nouvelles):
        for cellule in anciennes - nouvelles:
            if cellule in self.rectangles:
                self.rectangles[cellule].setVisible(False)

        for cellule in nouvelles - anciennes:
            if cellule in self.rectangles:
                self.rectangles[cellule].setVisible(True)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            pos = self.mapToScene(event.pos())
            ligne = int(pos.y() // TAILLE_CELLULE)
            colonne = int(pos.x() // TAILLE_CELLULE)

            if 0 <= ligne < self.nb_lignes and 0 <= colonne < self.nb_colonnes:
                # 🔔 prévenir main.py
                self.cellule_cliquee.emit(ligne, colonne)

        super().mousePressEvent(event)

    def wheelEvent(self, event):
        facteur = 1.25 if event.angleDelta().y() > 0 else 0.8
        self.scale(facteur, facteur)
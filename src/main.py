# main.py

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QLabel, QSlider
)
from PySide6.QtCore import QTimer, Qt

from life_logic import prochaine_generation
from life_view import LifeView

NB_LIGNES = 500
NB_COLONNES = 500


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Jeu de la Vie – Ultra Optimisé")
        self.resize(1300, 900)

        # =========================
        # État de la simulation
        # =========================
        self.cellules_vivantes = set()
        self.generation = 0

        # =========================
        # Vue
        # =========================
        self.vue = LifeView(NB_LIGNES, NB_COLONNES)
        self.vue.cellule_cliquee.connect(self.toggle_cellule)

        # =========================
        # Timer
        # =========================
        self.timer = QTimer()
        self.timer.timeout.connect(self.etape)

        # =========================
        # Boutons
        # =========================
        self.bouton_start = QPushButton("▶ Start")
        bouton_reset = QPushButton("🧹 Reset")

        self.bouton_start.clicked.connect(self.start_stop)
        bouton_reset.clicked.connect(self.reset)

        # =========================
        # Vitesse
        # =========================
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(10, 100)
        self.slider.setValue(20)
        self.slider.valueChanged.connect(self.changer_vitesse)

        self.label_vitesse = QLabel("Vitesse : 20 ms")

        # =========================
        # Infos (nouveau)
        # =========================
        self.label_generation = QLabel("Génération : 0")
        self.label_population = QLabel("Population : 0")

        # =========================
        # Layout haut
        # =========================
        top = QHBoxLayout()
        top.addWidget(self.bouton_start)
        top.addWidget(bouton_reset)
        top.addSpacing(15)
        top.addWidget(self.label_vitesse)
        top.addWidget(self.slider)
        top.addSpacing(20)
        top.addWidget(self.label_generation)
        top.addWidget(self.label_population)
        top.addStretch()

        # =========================
        # Layout principal
        # =========================
        conteneur = QWidget()
        layout = QVBoxLayout(conteneur)
        layout.addLayout(top)
        layout.addWidget(self.vue)
        self.setCentralWidget(conteneur)

        self.changer_vitesse()

    # =========================
    # Fonctions UI
    # =========================
    def changer_vitesse(self):
        v = self.slider.value()
        self.timer.setInterval(v)
        self.label_vitesse.setText(f"Vitesse : {v} ms")

    def start_stop(self):
        if self.timer.isActive():
            self.timer.stop()
            self.bouton_start.setText("▶ Start")
        else:
            self.timer.start()
            self.bouton_start.setText("⏸ Stop")

    # =========================
    # Simulation
    # =========================
    def etape(self):
        anciennes = self.cellules_vivantes
        nouvelles = prochaine_generation(self.cellules_vivantes)

        self.cellules_vivantes = nouvelles
        self.vue.mettre_a_jour(anciennes, nouvelles)

        self.generation += 1
        self.label_generation.setText(f"Génération : {self.generation}")
        self.label_population.setText(
            f"Population : {len(self.cellules_vivantes)}"
        )

    def reset(self):
        anciennes = self.cellules_vivantes
        self.cellules_vivantes = set()
        self.vue.mettre_a_jour(anciennes, set())

        self.generation = 0
        self.label_generation.setText("Génération : 0")
        self.label_population.setText("Population : 0")

    def toggle_cellule(self, ligne, colonne):
        cellule = (ligne, colonne)

        if cellule in self.cellules_vivantes:
            self.cellules_vivantes.remove(cellule)
            self.vue.mettre_a_jour({cellule}, set())
        else:
            self.cellules_vivantes.add(cellule)
            self.vue.mettre_a_jour(set(), {cellule})

        self.label_population.setText(
            f"Population : {len(self.cellules_vivantes)}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    fenetre = MainWindow()
    fenetre.show()
    sys.exit(app.exec())
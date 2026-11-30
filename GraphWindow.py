from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QComboBox, QHBoxLayout, QVBoxLayout
)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graphs – Heat Transfer Simulation")
        self.setMinimumSize(720, 560)

        self.title_label = QLabel("Temperature vs. Time")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.body_label = QLabel("Body to plot:")

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("secondary_button")
        self.export_button = QPushButton("Export to CSV")
        self.export_button.setObjectName("export_button")

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setMinimumSize(600, 380)
        self.ax = self.figure.add_subplot()
        self.style_graph()

        controls_layout = QHBoxLayout()
        controls_layout.addWidget(self.body_label)
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addStretch()
        controls_layout.addWidget(self.export_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.canvas)
        main_layout.setContentsMargins(25, 20, 25, 20)
        self.setLayout(main_layout)

    def style_graph(self):
        self.figure.set_facecolor("#f4f6fb")
        self.ax.set_facecolor("white")
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.spines["left"].set_color("#94a3b8")
        self.ax.spines["bottom"].set_color("#94a3b8")
        self.ax.tick_params(colors="#475569", labelsize=9)
        self.ax.set_xlabel("Time [s]", fontsize=10, color="#334155")
        self.ax.set_ylabel("Temperature [°C]", fontsize=10, color="#334155")
        self.ax.set_title("Body temperatures during the experiment", fontsize=12,
                          fontweight="bold", color="#1e3a8a")
        self.ax.grid(True, color="#e2e8f0")
        self.ax.set_ylim(0, 200)
        self.figure.subplots_adjust(left=0.11, right=0.97, top=0.9, bottom=0.13)
        self.canvas.draw()

if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = GraphWindow()
    window.show()
    app.exec()

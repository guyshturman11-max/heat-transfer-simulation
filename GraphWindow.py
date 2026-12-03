from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QComboBox, QHBoxLayout, QVBoxLayout,
    QFileDialog
)
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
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

        self.draw_button = QPushButton("Plot Temperature")
        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button = QPushButton("Clear All")
        self.clear_button.setObjectName("secondary_button")
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button = QPushButton("Export to CSV")
        self.export_button.setObjectName("export_button")
        self.export_button.clicked.connect(self.export_to_csv)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setMinimumSize(600, 380)
        self.ax = self.figure.add_subplot()
        self.style_graph()

        self.status_label = QLabel("Run an experiment in the main window, then press Plot Temperature")
        self.status_label.setObjectName("subtitle")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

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
        main_layout.addWidget(self.status_label)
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
    def has_data(self):
        if self.main_window is None or len(self.main_window.time_history) == 0:
            self.status_label.setText("No data yet – press Start in the main window first")
            return False
        return True

    def draw_graph(self):
        if not self.has_data():
            return

        time_history = self.main_window.time_history
        if self.body_combo.currentIndex() == 0:
            temperatures = self.main_window.body1_temp_history
            color = "#dc2626"
        else:
            temperatures = self.main_window.body2_temp_history
            color = "#2563eb"

        self.ax.plot(time_history, temperatures, color=color, linewidth=2,
                     label=self.body_combo.currentText())
        self.ax.legend(loc="best")
        self.canvas.draw()
        self.status_label.setText(f"Drew {self.body_combo.currentText()} ({len(time_history)} points)")

    def clear_graph(self):
        self.ax.clear()
        self.style_graph()
        self.status_label.setText("Graph cleared")

    def export_to_csv(self):
        if not self.has_data():
            return

        filename, _ = QFileDialog.getSaveFileName(
            self, "Export experiment data", "experiment_data.csv", "CSV files (*.csv)"
        )
        if filename == "":
            self.status_label.setText("Export cancelled")
            return

        time_history = self.main_window.time_history
        body1 = self.main_window.body1_temp_history
        body2 = self.main_window.body2_temp_history

        try:
            with open(filename, "w") as f:
                f.write("Time [s],Body 1 temperature [C],Body 2 temperature [C]\n")
                for i in range(len(time_history)):
                    f.write(f"{time_history[i]:.2f},{body1[i]:.4f},{body2[i]:.4f}\n")
        except PermissionError:
            self.status_label.setText("Cannot save – close the file in Excel and try again")
            return

        self.status_label.setText(f"Saved {len(time_history)} rows to {filename}")
        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = GraphWindow()
    window.show()
    app.exec()

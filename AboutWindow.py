from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QFormLayout
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

GITHUB_URL = "https://github.com/guyshturman11-max/heat-transfer-simulation"


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About – Heat Transfer Simulation")
        self.setFixedSize(540, 580)

        self.image_label = QLabel()
        pixmap = QPixmap("images/about.png")
        pixmap = pixmap.scaled(480, 225)
        self.image_label.setPixmap(pixmap)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setObjectName("about_image")

        self.title_label = QLabel("Heat Transfer Simulation")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.version_label = QLabel("Version 1.0")
        self.version_label.setObjectName("subtitle")
        self.version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.description_label = QLabel(
            "Two bodies at different temperatures touch each other. "
            "Heat flows from the hot body to the cold one until their temperatures meet. "
            "Set the mass, heat capacity and starting temperature of each body, "
            "choose the conductivity between them, and watch the simulation run. "
            "Bonus: materials, heaters, auto stop and simulation speed."
        )
        self.description_label.setWordWrap(True)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setObjectName("about_description")

        self.author_label = QLabel("Guy Shturman")
        self.course_label = QLabel("Practical Programming – Dr. Tal Alon")
        self.tools_label = QLabel("Python · PySide6 · Matplotlib")

        self.github_label = QLabel(f'<a href="{GITHUB_URL}">View the project on GitHub</a>')
        self.github_label.setOpenExternalLinks(True)
        self.github_label.setObjectName("github_link")

        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close_clicked)

        info_form = QFormLayout()
        info_form.addRow("Created by:", self.author_label)
        info_form.addRow("Course:", self.course_label)
        info_form.addRow("Built with:", self.tools_label)
        info_form.addRow("Source code:", self.github_label)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.close_button)
        button_layout.addStretch()

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.image_label)
        main_layout.addWidget(self.title_label)
        main_layout.addWidget(self.version_label)
        main_layout.addWidget(self.description_label)
        main_layout.addLayout(info_form)
        main_layout.addStretch()
        main_layout.addLayout(button_layout)
        main_layout.setContentsMargins(30, 25, 30, 25)
        self.setLayout(main_layout)

    def close_clicked(self):
        self.hide()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = AboutWindow()
    window.show()
    app.exec()

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QSlider, QDoubleSpinBox,
    QHBoxLayout, QVBoxLayout, QFormLayout
)
from PySide6.QtCore import Qt
from AboutWindow import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulation")
        self.setMinimumSize(760, 560)

        self.title_label = QLabel("Heat Transfer Between Two Bodies")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.subtitle_label = QLabel("Set the starting temperatures with the sliders, then press Start")
        self.subtitle_label.setObjectName("subtitle")
        self.subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_name_label = QLabel("Body 1")
        self.left_name_label.setObjectName("body_name")
        self.left_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_body_display = QLabel()
        self.left_body_display.setObjectName("body_display")
        self.left_body_display.setMinimumSize(130, 200)
        self.left_body_display.setStyleSheet("background-color: rgb(255, 0, 0);")

        self.left_temperature_slider = QSlider(Qt.Orientation.Vertical)
        self.left_temperature_slider.setRange(0, 2000)
        self.left_temperature_slider.setValue(2000)
        self.left_temperature_slider.setMinimumHeight(200)

        self.left_temperature_spin = QDoubleSpinBox()
        self.left_temperature_spin.setRange(0, 200)
        self.left_temperature_spin.setDecimals(2)
        self.left_temperature_spin.setSuffix(" °C")
        self.left_temperature_spin.setValue(200)
        self.left_temperature_spin.setReadOnly(True)
        self.left_temperature_spin.setObjectName("temperature_display")

        self.left_mass_spin = QDoubleSpinBox()
        self.left_mass_spin.setRange(0.01, 1000)
        self.left_mass_spin.setDecimals(2)
        self.left_mass_spin.setSuffix(" kg")
        self.left_mass_spin.setValue(1)

        self.left_heat_capacity_spin = QDoubleSpinBox()
        self.left_heat_capacity_spin.setRange(1, 10000)
        self.left_heat_capacity_spin.setDecimals(1)
        self.left_heat_capacity_spin.setSuffix(" J/(kg·°C)")
        self.left_heat_capacity_spin.setValue(450)

        self.right_name_label = QLabel("Body 2")
        self.right_name_label.setObjectName("body_name")
        self.right_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.right_body_display = QLabel()
        self.right_body_display.setObjectName("body_display")
        self.right_body_display.setMinimumSize(130, 200)
        self.right_body_display.setStyleSheet("background-color: rgb(25, 0, 0);")

        self.right_temperature_slider = QSlider(Qt.Orientation.Vertical)
        self.right_temperature_slider.setRange(0, 2000)
        self.right_temperature_slider.setValue(200)
        self.right_temperature_slider.setMinimumHeight(200)

        self.right_temperature_spin = QDoubleSpinBox()
        self.right_temperature_spin.setRange(0, 200)
        self.right_temperature_spin.setDecimals(2)
        self.right_temperature_spin.setSuffix(" °C")
        self.right_temperature_spin.setValue(20)
        self.right_temperature_spin.setReadOnly(True)
        self.right_temperature_spin.setObjectName("temperature_display")

        self.right_mass_spin = QDoubleSpinBox()
        self.right_mass_spin.setRange(0.01, 1000)
        self.right_mass_spin.setDecimals(2)
        self.right_mass_spin.setSuffix(" kg")
        self.right_mass_spin.setValue(1)

        self.right_heat_capacity_spin = QDoubleSpinBox()
        self.right_heat_capacity_spin.setRange(1, 10000)
        self.right_heat_capacity_spin.setDecimals(1)
        self.right_heat_capacity_spin.setSuffix(" J/(kg·°C)")
        self.right_heat_capacity_spin.setValue(450)

        self.heat_flow_label = QLabel("⇄")
        self.heat_flow_label.setObjectName("heat_flow")
        self.heat_flow_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_label = QLabel("Conductivity")
        self.conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_spin = QDoubleSpinBox()
        self.conductivity_spin.setRange(0.01, 1000)
        self.conductivity_spin.setDecimals(2)
        self.conductivity_spin.setSuffix(" W/°C")
        self.conductivity_spin.setValue(10)

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.setObjectName("start_stop_button")

        self.graph_button = QPushButton("Graphs")
        self.graph_button.clicked.connect(self.open_graph_window)
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.open_about_window)

        left_picture_layout = QHBoxLayout()
        left_picture_layout.addWidget(self.left_body_display)
        left_picture_layout.addWidget(self.left_temperature_slider)

        left_form = QFormLayout()
        left_form.addRow("Temperature:", self.left_temperature_spin)
        left_form.addRow("Mass:", self.left_mass_spin)
        left_form.addRow("Heat capacity:", self.left_heat_capacity_spin)

        left_layout = QVBoxLayout()
        left_layout.addWidget(self.left_name_label)
        left_layout.addLayout(left_picture_layout)
        left_layout.addLayout(left_form)

        right_picture_layout = QHBoxLayout()
        right_picture_layout.addWidget(self.right_temperature_slider)
        right_picture_layout.addWidget(self.right_body_display)

        right_form = QFormLayout()
        right_form.addRow("Temperature:", self.right_temperature_spin)
        right_form.addRow("Mass:", self.right_mass_spin)
        right_form.addRow("Heat capacity:", self.right_heat_capacity_spin)

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.right_name_label)
        right_layout.addLayout(right_picture_layout)
        right_layout.addLayout(right_form)

        middle_layout = QVBoxLayout()
        middle_layout.addStretch()
        middle_layout.addWidget(self.heat_flow_label)
        middle_layout.addWidget(self.conductivity_label)
        middle_layout.addWidget(self.conductivity_spin)
        middle_layout.addStretch()

        bodies_layout = QHBoxLayout()
        bodies_layout.addLayout(left_layout)
        bodies_layout.addSpacing(20)
        bodies_layout.addLayout(middle_layout)
        bodies_layout.addSpacing(20)
        bodies_layout.addLayout(right_layout)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.about_button)
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.start_stop_button)
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.graph_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addWidget(self.subtitle_label)
        main_layout.addSpacing(10)
        main_layout.addLayout(bodies_layout)
        main_layout.addSpacing(10)
        main_layout.addLayout(buttons_layout)
        main_layout.setContentsMargins(25, 20, 25, 20)
        self.setLayout(main_layout)

    def open_about_window(self):
        self.about_window.show()

    def open_graph_window(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.about_window.close()
        self.graph_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = HeatTransfer()
    window.show()
    app.exec()

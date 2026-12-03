from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QSlider, QDoubleSpinBox,
    QHBoxLayout, QVBoxLayout, QFormLayout, QComboBox, QCheckBox
)
from PySide6.QtCore import Qt, QTimer
from Body import Body

MATERIAL_NAMES = ["Custom", "Aluminum", "Copper", "Iron", "Steel", "Lead", "Glass", "Water"]
MATERIAL_HEAT_CAPACITIES = [0, 897, 385, 449, 490, 129, 840, 4186]
from AboutWindow import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)

        self.time_step = 0.05
        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.body1 = None
        self.body2 = None

        self.speed = 1
        self.equal_tolerance = 0.05

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulation")
        self.setMinimumSize(840, 660)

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
        self.left_temperature_slider.valueChanged.connect(self.left_temperature_changed)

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
        self.left_heat_capacity_spin.setValue(449)
        self.left_heat_capacity_spin.valueChanged.connect(self.left_heat_capacity_edited)

        self.left_material_combo = QComboBox()
        self.left_material_combo.addItems(MATERIAL_NAMES)
        self.left_material_combo.setCurrentText("Iron")
        self.left_material_combo.currentIndexChanged.connect(self.left_material_changed)

        self.left_heater_spin = QDoubleSpinBox()
        self.left_heater_spin.setRange(0, 5000)
        self.left_heater_spin.setDecimals(0)
        self.left_heater_spin.setSuffix(" W")
        self.left_heater_spin.setValue(0)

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
        self.right_temperature_slider.valueChanged.connect(self.right_temperature_changed)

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
        self.right_heat_capacity_spin.setValue(449)
        self.right_heat_capacity_spin.valueChanged.connect(self.right_heat_capacity_edited)

        self.right_material_combo = QComboBox()
        self.right_material_combo.addItems(MATERIAL_NAMES)
        self.right_material_combo.setCurrentText("Iron")
        self.right_material_combo.currentIndexChanged.connect(self.right_material_changed)

        self.right_heater_spin = QDoubleSpinBox()
        self.right_heater_spin.setRange(0, 5000)
        self.right_heater_spin.setDecimals(0)
        self.right_heater_spin.setSuffix(" W")
        self.right_heater_spin.setValue(0)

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

        self.speed_label = QLabel("Speed")
        self.speed_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.speed_combo = QComboBox()
        self.speed_combo.addItems(["×1 (real time)", "×5", "×10", "×50"])
        self.speed_combo.currentIndexChanged.connect(self.speed_changed)

        self.auto_stop_checkbox = QCheckBox("Auto stop when equal")
        self.auto_stop_checkbox.setChecked(True)

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("subtitle")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.setObjectName("start_stop_button")
        self.start_stop_button.toggled.connect(self.start_stop_button_method)

        self.graph_button = QPushButton("Open Graph Window")
        self.graph_button.clicked.connect(self.open_graph_window)
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.open_about_window)

        left_picture_layout = QHBoxLayout()
        left_picture_layout.addWidget(self.left_body_display)
        left_picture_layout.addWidget(self.left_temperature_slider)

        left_form = QFormLayout()
        left_form.addRow("Temperature:", self.left_temperature_spin)
        left_form.addRow("Mass:", self.left_mass_spin)
        left_form.addRow("Material:", self.left_material_combo)
        left_form.addRow("Heat capacity:", self.left_heat_capacity_spin)
        left_form.addRow("Heater power:", self.left_heater_spin)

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
        right_form.addRow("Material:", self.right_material_combo)
        right_form.addRow("Heat capacity:", self.right_heat_capacity_spin)
        right_form.addRow("Heater power:", self.right_heater_spin)

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.right_name_label)
        right_layout.addLayout(right_picture_layout)
        right_layout.addLayout(right_form)

        middle_layout = QVBoxLayout()
        middle_layout.addStretch()
        middle_layout.addWidget(self.heat_flow_label)
        middle_layout.addWidget(self.conductivity_label)
        middle_layout.addWidget(self.conductivity_spin)
        middle_layout.addSpacing(15)
        middle_layout.addWidget(self.speed_label)
        middle_layout.addWidget(self.speed_combo)
        middle_layout.addSpacing(15)
        middle_layout.addWidget(self.auto_stop_checkbox)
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
        main_layout.addWidget(self.status_label)
        main_layout.setContentsMargins(25, 20, 25, 20)
        self.setLayout(main_layout)

    def temperature_to_color(self, temperature):
        red = int(temperature / 200 * 255)
        if red > 255:
            red = 255
        if red < 0:
            red = 0
        return f"background-color: rgb({red}, 0, 0);"

    def left_temperature_changed(self, value):
        if self.timer.isActive():
            return
        temperature = value / 10
        self.left_temperature_spin.setValue(temperature)
        self.left_body_display.setStyleSheet(self.temperature_to_color(temperature))

    def right_temperature_changed(self, value):
        if self.timer.isActive():
            return
        temperature = value / 10
        self.right_temperature_spin.setValue(temperature)
        self.right_body_display.setStyleSheet(self.temperature_to_color(temperature))

    def start_stop_button_method(self, checked):
        if checked:
            try:
                self.body1 = Body(self.left_mass_spin.value(),
                                  self.left_heat_capacity_spin.value(),
                                  self.left_temperature_spin.value())
                self.body2 = Body(self.right_mass_spin.value(),
                                  self.right_heat_capacity_spin.value(),
                                  self.right_temperature_spin.value())
            except ValueError as e:
                print("Cannot start:", e)
                self.start_stop_button.setChecked(False)
                return

            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            self.set_inputs_enabled(False)
            self.start_stop_button.setText("Stop")
            self.status_label.setText("Running...")
            self.timer.start(int(self.time_step * 1000))
        else:
            self.timer.stop()
            self.start_stop_button.setText("Start")
            if self.status_label.text() == "Running..." or self.status_label.text().startswith("Time:"):
                self.status_label.setText(f"Stopped at t = {self.current_time:.1f} s")
            self.set_inputs_enabled(True)

    def set_inputs_enabled(self, enabled):
        self.left_temperature_slider.setEnabled(enabled)
        self.right_temperature_slider.setEnabled(enabled)
        self.left_mass_spin.setEnabled(enabled)
        self.right_mass_spin.setEnabled(enabled)
        self.left_heat_capacity_spin.setEnabled(enabled)
        self.right_heat_capacity_spin.setEnabled(enabled)
        self.conductivity_spin.setEnabled(enabled)
        self.left_material_combo.setEnabled(enabled)
        self.right_material_combo.setEnabled(enabled)

    def timer_method(self):
        conductivity = self.conductivity_spin.value()
        heater1 = self.left_heater_spin.value()
        heater2 = self.right_heater_spin.value()

        stability = conductivity * self.time_step * (
            1 / (self.body1.mass * self.body1.heat_capacity)
            + 1 / (self.body2.mass * self.body2.heat_capacity)
        )
        sub_steps = int(stability / 0.5) + 1
        dt = self.time_step / sub_steps

        for step in range(self.speed):
            for sub_step in range(sub_steps):
                heat_current1 = conductivity * (self.body2.temperature - self.body1.temperature)
                heat_current2 = conductivity * (self.body1.temperature - self.body2.temperature)

                heat1 = (heat_current1 + heater1) * dt
                heat2 = (heat_current2 + heater2) * dt

                temperature1 = self.body1.add_heat(heat1)
                temperature2 = self.body2.add_heat(heat2)

            self.current_time = self.current_time + self.time_step
            self.time_history.append(self.current_time)
            self.body1_temp_history.append(temperature1)
            self.body2_temp_history.append(temperature2)

        self.update_displays(temperature1, temperature2)
        difference = temperature1 - temperature2
        if difference < 0:
            difference = -difference
        self.status_label.setText(f"Time: {self.current_time:.1f} s    |    ΔT = {difference:.2f} °C")

        if self.auto_stop_checkbox.isChecked() and difference < self.equal_tolerance:
            self.status_label.setText(f"Temperatures are equal at t = {self.current_time:.1f} s (T = {temperature1:.2f} °C)")
            self.start_stop_button.setChecked(False)

        elif temperature1 >= 200 or temperature2 >= 200:
            self.status_label.setText("Stopped: a body reached 200 °C (the top of the scale)")
            self.start_stop_button.setChecked(False)

    def update_displays(self, temperature1, temperature2):
        self.left_temperature_slider.setValue(int(temperature1 * 10))
        self.right_temperature_slider.setValue(int(temperature2 * 10))
        self.left_temperature_spin.setValue(temperature1)
        self.right_temperature_spin.setValue(temperature2)
        self.left_body_display.setStyleSheet(self.temperature_to_color(temperature1))
        self.right_body_display.setStyleSheet(self.temperature_to_color(temperature2))

    def speed_changed(self, index):
        speeds = [1, 5, 10, 50]
        self.speed = speeds[index]

    def left_material_changed(self, index):
        if index > 0:
            self.left_heat_capacity_spin.setValue(MATERIAL_HEAT_CAPACITIES[index])

    def right_material_changed(self, index):
        if index > 0:
            self.right_heat_capacity_spin.setValue(MATERIAL_HEAT_CAPACITIES[index])

    def left_heat_capacity_edited(self, value):
        index = self.left_material_combo.currentIndex()
        if index > 0 and value != MATERIAL_HEAT_CAPACITIES[index]:
            self.left_material_combo.setCurrentIndex(0)

    def right_heat_capacity_edited(self, value):
        index = self.right_material_combo.currentIndex()
        if index > 0 and value != MATERIAL_HEAT_CAPACITIES[index]:
            self.right_material_combo.setCurrentIndex(0)

    def open_about_window(self):
        self.about_window.show()

    def open_graph_window(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.timer.stop()
        self.about_window.close()
        self.graph_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = HeatTransfer()
    window.show()
    app.exec()

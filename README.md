# Heat Transfer Simulation

A desktop app (Python + PySide6) that simulates heat conduction between two bodies in contact.
Set each body's temperature, mass and material, choose the conductivity between them, press **Start** and watch the temperatures meet: in numbers, in color and on a graph.

Built as the "Heat Transfer – physics in the computer" assignment for the Practical Programming course (Dr. Tal Alon).

![Main window](images/screenshot_main.png)

## Features

- Drag the sliders to set the starting temperatures (0–200 °C). The color of each body updates while you drag: black at 0 °C, full red at 200 °C.
- Start / Stop toggle button that runs the simulation with a `QTimer`.
- Graph window: draw the temperature of Body 1 and/or Body 2 against time, clear the graph, and export the experiment to a CSV file (you choose where to save it; it then opens automatically on any operating system).
- About window with a link to this repository.

### Bonus features

- **Material picker**: choose aluminum, copper, iron, steel, lead, glass or water to fill in the heat capacity, or type a custom value.
- **Heaters**: give each body a heater with a power in watts.
- **Auto stop**: the simulation stops by itself when the two temperatures are equal (within 0.05 °C).
- **Simulation speed**: ×1 (real time), ×5, ×10 or ×50.
- **Numerical stability**: the time step is split into smaller sub-steps automatically when the input values would make the simulation jump past the equilibrium temperature.
- **Status bar**: shows the experiment time, the temperature difference, and why the simulation stopped.
- Custom design with a shared Qt style sheet (`style.qss`).

![Graph window](images/screenshot_graph.png)

## The physics

Every time step Δt (0.05 s):

| Quantity | Formula | Unit |
|---|---|---|
| Heat current into body 1 | I₁ = σ · (T₂ − T₁) | W |
| Heat current into body 2 | I₂ = σ · (T₁ − T₂) | W |
| Heat added in one step | ΔQ = (I + P_heater) · Δt | J |
| Temperature change | ΔT = ΔQ / (m · c) | °C |

Assumptions: each body has one uniform temperature, no heat is lost to the surroundings, and σ and c do not depend on temperature.
Without heaters the bodies end at

T_eq = (m₁c₁T₁ + m₂c₂T₂) / (m₁c₁ + m₂c₂)

## How to run

Requirements: [uv](https://docs.astral.sh/uv/). Works on Windows, macOS and Linux.

```bash
git clone https://github.com/guyshturman11-max/heat-transfer-simulation.git
cd heat-transfer-simulation
uv sync
uv run Main.py
```

Run the app from the project folder, so it can find `style.qss` and the `images` folder.

## Project structure

| File | What it does |
|---|---|
| `Main.py` | Main window (`HeatTransfer`) and the simulation |
| `Body.py` | `Body` class: mass, heat capacity, temperature and `add_heat()` |
| `GraphWindow.py` | Graph window: plot, clear and export to CSV |
| `AboutWindow.py` | About window |
| `style.qss` | Shared style sheet for all windows |
| `images/` | About picture, spin box arrows and screenshots |

Run `Body.py` on its own to see its self-test.

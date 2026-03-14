# AI EDA Odyssey

Welcome to the **AI EDA Odyssey**! This is a prototype project designed to demonstrate how Electronic Design Automation (EDA) and simulation workflows can be programmatically controlled by AI.

## 🚀 Project Overview

This repository contains Python scripts capable of generating standardized electronics files used by tools like **KiCAD**, **LibrePCB**, **Ngspice**, and **Qucs-s**.

### 🔌 Circuit Simulation (Ngspice & Qucs-s)
In the `scripts/` folder:
*   `generate_ngspice.py`: A Python script that dynamically generates an **Ngspice** compatible standard SPICE netlist (`.cir`). It sets up a basic RC circuit and configures a `.tran` command to simulate a transient response to a voltage pulse. This allows an AI to dynamically write, run, and evaluate electrical simulations without needing a graphical schematic editor.

### 🖨️ PCB Layout & Design (KiCAD & LibrePCB)
*   `generate_kicad_pcb.py`: **KiCAD** relies heavily on an open, text-based S-expression file syntax for its schematics and board layouts. This Python script programmatically constructs a complete, valid `.kicad_pcb` file. It sets up layers, sets net classes, and dynamically routes basic traces between defined physical coordinates. This demonstrates the capability of writing algorithmic or AI-driven auto-routers.

## 🛠 Next Steps
You can run the generation scripts using Python 3 to populate the model folders:
```bash
python3 scripts/generate_ngspice.py
python3 scripts/generate_kicad_pcb.py
```
This will generate `circuits/rc_transient_sim.cir` to be opened in Qucs/Ngspice, and `boards/ai_generated_layout.kicad_pcb` to be immediately opened in KiCAD PCBNew.

## 📦 GitHub Deployment
To push this project to an external repository:
1. Create an empty repository on GitHub.
2. Link it using: `git remote add origin <your-repo-url>`
3. Push using: `git push -u origin main`

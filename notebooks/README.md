# Interactive Notebooks

This folder contains executable notebooks for the most important topics in the course.

## Available Notebooks

### 1. Grover's Algorithm (`01_grovers_algorithm.py`)
- Full implementation of Grover's search
- Oracle and diffusion operator
- Runs on Aer simulator
- Can be extended to real IBM Quantum hardware

**How to use:**
```bash
pip install qiskit qiskit-aer matplotlib
jupyter notebook 01_grovers_algorithm.py
```

### 2. Quantum Machine Learning (`02_pennylane_qml.py`)
- Hybrid quantum-classical neural network
- Uses PennyLane + PyTorch
- Includes training loop and evaluation

**How to use:**
```bash
pip install pennylane torch
jupyter notebook 02_pennylane_qml.py
```

## Real Jupyter Notebooks

This folder contains ready-to-use `.ipynb` files:
- `01_grovers_algorithm.ipynb` — Grover's search algorithm
- `02_pennylane_qml.ipynb` — Quantum Machine Learning
- `03_qaoa_optimization.ipynb` — QAOA for combinatorial optimization

You can open them directly in Jupyter or VS Code.

## Recommended Workflow

1. Start with `01_grovers_algorithm.py`
2. Modify the marked state and number of iterations
3. Try running on real hardware (see Qiskit section in modules)
4. Move to the PennyLane notebook for Quantum ML

These notebooks are designed to be extended into your capstone projects.
# Prerequisites

## Required Knowledge

- **Python**: Intermediate level (classes, decorators, numpy/pandas)
- **Basic Math**:
  - Linear algebra (vectors, matrices, eigenvalues) — we'll refresh
  - Probability and statistics
  - Complex numbers (comfort with i, e^{iθ})

## Recommended Background

- Algorithms and data structures (Big-O, search, sorting)
- Familiarity with classical optimization or machine learning is a plus
- Git and GitHub workflow

## What We Will Teach You

You do **not** need:
- Deep physics background
- Quantum mechanics
- Advanced linear algebra (we'll use it practically)

We will teach you the minimal math needed through code and visualizations.

## Setup Instructions

### 1. Python Environment

```bash
python -m venv quantum-env
source quantum-env/bin/activate
pip install numpy matplotlib jupyter
```

### 2. Quantum Frameworks (install as you progress)

```bash
# Qiskit (recommended first)
pip install qiskit qiskit-ibm-runtime qiskit-aer

# Cirq
pip install cirq

# PennyLane (for QML)
pip install pennylane
```

### 3. Optional: IBM Quantum Account

1. Create a free account at https://quantum-computing.ibm.com/
2. Get your API token
3. Save it locally (never commit to git)

We'll guide you through this in Module 4.

## Learning Resources While Taking the Course

- Keep a notebook (digital or physical) for "quantum intuition" notes
- Join the [Quantum Computing Stack Exchange](https://quantumcomputing.stackexchange.com/)
- Follow IBM Quantum, Google Quantum AI, and PennyLane on X/LinkedIn

## Time Commitment

- 6-8 hours per week for 8 weeks
- Or self-paced (recommended minimum 4 hours/week)
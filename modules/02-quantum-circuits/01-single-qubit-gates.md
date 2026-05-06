# Single-Qubit Gates

## Introduction

Quantum gates are the building blocks of quantum circuits. Unlike classical logic gates, quantum gates are **reversible** and represented by **unitary matrices**.

All single-qubit gates can be visualized as rotations on the Bloch sphere.

## The Pauli Gates

### X Gate (NOT / Bit Flip)

```math
X = [[0, 1],
     [1, 0]]
```

- Flips |0⟩ ↔ |1⟩
- Equivalent to classical NOT

### Y Gate

```math
Y = [[0, -i],
     [i,  0]]
```

### Z Gate (Phase Flip)

```math
Z = [[1,  0],
     [0, -1]]
```

- Leaves |0⟩ unchanged
- Adds a phase of -1 to |1⟩

## The Hadamard Gate (H)

The most important gate for creating superposition.

```math
H = 1/√2 * [[1,  1],
            [1, -1]]
```

Effects:
- H|0⟩ = |+⟩ = (|0⟩ + |1⟩)/√2
- H|1⟩ = |−⟩ = (|0⟩ - |1⟩)/√2

**App Developer Intuition**: Think of it as putting a coin in a "spinning" state where it has equal chance of landing heads or tails.

## Phase Gates

### S Gate (Phase)

```math
S = [[1, 0],
     [0, i]]
```

Adds a 90° phase shift.

### T Gate

```math
T = [[1, 0],
     [0, e^(iπ/4)]]
```

Adds a 45° phase shift. Important for universal gate sets.

## Rotation Gates

General single-qubit rotations:

- **RX(θ)**: Rotation around X-axis by angle θ
- **RY(θ)**: Rotation around Y-axis
- **RZ(θ)**: Rotation around Z-axis

These give you full control over the Bloch sphere.

## Code Example (Qiskit)

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
import numpy as np

qc = QuantumCircuit(1)

# Apply gates
qc.h(0)        # Hadamard
qc.s(0)        # Phase (S)
qc.t(0)        # T gate
qc.rx(np.pi/4, 0)  # Rotation

print(Operator(qc).data)
```

## Key Takeaways for Engineers

- Quantum gates are **linear transformations** on state vectors
- They must be **unitary** (preserve probability)
- Most quantum algorithms are built from combinations of H, X, Z, and CNOT
- Small angle rotations are powerful for variational algorithms (VQE, QAOA)

## Next

[02-multi-qubit-gates.md](02-multi-qubit-gates.md)
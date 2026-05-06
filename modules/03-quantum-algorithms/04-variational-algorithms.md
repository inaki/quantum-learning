# Variational Quantum Algorithms (VQE & QAOA)

## Why Variational Algorithms?

On current NISQ hardware, deep circuits (like Shor's) are too noisy. Variational algorithms are **hybrid quantum-classical** and designed to work with shallow circuits.

## VQE – Variational Quantum Eigensolver

**Goal**: Find the lowest eigenvalue (ground state energy) of a Hamiltonian.

**Use cases**: Quantum chemistry, materials science, optimization.

**How it works**:
1. Prepare a parameterized quantum circuit (ansatz)
2. Measure the expectation value of the Hamiltonian
3. Use a classical optimizer to adjust parameters
4. Repeat until convergence

## QAOA – Quantum Approximate Optimization Algorithm

**Goal**: Solve combinatorial optimization problems (Max-Cut, TSP, scheduling, etc.).

**How it works**:
- Alternates between a "problem Hamiltonian" (encodes the cost function) and a "mixer Hamiltonian"
- Has a parameter p (number of layers). Higher p → better approximation.

## Why App Developers Should Care

Many real-world app problems are optimization problems:
- Route optimization
- Resource scheduling
- Portfolio optimization
- Recommendation systems
- Feature selection

QAOA is one of the most promising near-term algorithms for these.

## Simple QAOA Example (Max-Cut)

```python
import pennylane as qml  # We'll cover PennyLane soon
# or using Qiskit

from qiskit.circuit.library import QAOAAnsatz
from qiskit.quantum_info import SparsePauliOp

# Define Max-Cut problem as Ising Hamiltonian
hamiltonian = SparsePauliOp.from_list([
    ("ZZ", 1), ("IZ", 1), ("ZI", 1)
])

qaoa = QAOAAnsatz(hamiltonian, reps=2)
print(qaoa.decompose().draw())
```

## Current Status (2025)

- VQE is widely used in quantum chemistry research
- QAOA is actively researched for optimization
- Performance on real hardware is still limited but improving rapidly

## Next

We'll implement Grover's algorithm properly in the Qiskit section, then move to PennyLane for easier variational programming.
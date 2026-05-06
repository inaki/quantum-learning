# Qubits and Superposition

## The Qubit

A qubit is the basic unit of quantum information. Unlike a classical bit, it can be in state:

- |0⟩ (like classical 0)
- |1⟩ (like classical 1)
- α|0⟩ + β|1⟩ where |α|² + |β|² = 1 (superposition)

## Mathematical Representation

We represent a qubit state as a vector in ℂ²:

|ψ⟩ = α|0⟩ + β|1⟩ = [α, β]ᵀ

Where α and β are complex numbers called **probability amplitudes**.

When we measure the qubit:

- Probability of getting 0 = |α|²
- Probability of getting 1 = |β|²

## The Bloch Sphere

A useful visualization tool. Every pure qubit state corresponds to a point on the surface of a unit sphere.

- North pole = |0⟩
- South pole = |1⟩
- Equator = equal superposition states

## Creating Superposition

The Hadamard gate (H) is the most important gate for creating superposition:

H|0⟩ = (|0⟩ + |1⟩)/√2
H|1⟩ = (|0⟩ - |1⟩)/√2

## Code Example (Qiskit Preview)

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
qc.h(0)  # Apply Hadamard gate

state = Statevector(qc)
print(state)
```

## Key Intuition

Superposition is not "both 0 and 1 at the same time" in a classical sense. It's a weighted combination where the weights determine measurement probabilities.

The power comes from **interference** — amplitudes can add up or cancel out.

## Exercises

See `exercises/01-qubit-basics.ipynb` (to be added)

## Next

[03-entanglement-and-measurement.md](03-entanglement-and-measurement.md)
# Entanglement and Measurement

## What is Entanglement?

Entanglement is a quantum phenomenon where two or more qubits become correlated in such a way that the state of one cannot be described independently of the others — even when separated by large distances.

This is not just correlation. It's a deeper connection described by the quantum state.

## Bell State (Maximal Entanglement)

The simplest entangled state (Bell state |Φ⁺⟩):

|Φ⁺⟩ = (|00⟩ + |11⟩) / √2

If you measure the first qubit and get 0, the second qubit *instantaneously* becomes 0 (and same for 1). This holds no matter how far apart they are.

## Creating Entanglement

The standard way:
1. Put first qubit in superposition (Hadamard)
2. Apply CNOT gate with first qubit as control

```python
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)  # Creates Bell state
```

## Measurement

Measurement is the interface between quantum and classical worlds.

- It is irreversible
- It collapses the state to one of the basis states
- You get classical bits as output

In code, we use measurement operations to extract results:

```python
qc.measure([0,1], [0,1])  # measure qubits 0,1 into classical bits 0,1
```

## No-Communication Theorem

You cannot use entanglement to send information faster than light. The correlations only become apparent when you compare results classically.

## Why Entanglement Matters

- Essential resource for quantum teleportation
- Enables quantum error correction
- Powers the advantage in many quantum algorithms
- Foundation of quantum networking and distributed quantum computing

## Next Steps

Now that you understand the fundamentals, let's move to actually building quantum circuits in Module 2.
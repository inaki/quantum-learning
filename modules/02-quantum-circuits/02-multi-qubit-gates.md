# Multi-Qubit Gates

## Why Multi-Qubit Gates Matter

Single-qubit gates create superposition. Multi-qubit gates create **entanglement** — the real source of quantum advantage.

## The CNOT Gate (Controlled-NOT)

The most important two-qubit gate.

- If control qubit is |1⟩, it flips the target qubit
- If control is |0⟩, target is unchanged

Truth table:
- |00⟩ → |00⟩
- |01⟩ → |01⟩
- |10⟩ → |11⟩
- |11⟩ → |10⟩

This is the gate that creates entanglement when combined with Hadamard.

## The SWAP Gate

Exchanges the state of two qubits.

Useful for routing qubits on hardware where not all qubits are directly connected.

## The Toffoli Gate (CCNOT)

- Three-qubit gate
- Flips target only if both controls are |1⟩
- Universal for classical reversible computing
- Important in quantum error correction

## Building Entanglement

The canonical way to create a Bell pair:

```python
qc = QuantumCircuit(2)
qc.h(0)      # Superposition on first qubit
qc.cx(0, 1)  # Entangle with second qubit
```

## Controlled Gates (General Pattern)

You can turn almost any single-qubit gate into a controlled version:

- Controlled-H
- Controlled-Phase (CPHASE)
- Controlled-RZ, etc.

These are heavily used in variational algorithms and quantum machine learning.

## Circuit Example: Creating GHZ State

```python
qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(0, 2)
# Now all three qubits are entangled
```

## For App Developers: Why This Matters

Most real quantum applications (optimization, chemistry, ML) require entanglement between many qubits. Understanding how to build and manipulate entangled states is key to writing effective quantum code.

## Next

[03-circuit-visualization-and-design.md](03-circuit-visualization-and-design.md)
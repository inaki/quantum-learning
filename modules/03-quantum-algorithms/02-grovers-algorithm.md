# Grover's Search Algorithm

## The Problem

Given an unstructured database of N items, find one marked item.

**Classical**: O(N) queries (linear search)
**Grover's**: O(√N) queries → **quadratic speedup**

This is one of the most practical quantum algorithms.

## How It Works (Intuition)

Grover's algorithm uses **amplitude amplification**:

1. Start with equal superposition over all items
2. Use an **oracle** that marks the solution by flipping its phase
3. Use a **diffusion operator** that amplifies the amplitude of the marked state
4. Repeat ~√N times
5. Measure → high probability of getting the solution

## The Oracle

The oracle is a black box that recognizes solutions. For example, for searching number `x`:

It flips the phase of the state |x⟩.

## Diffusion Operator (Inversion about the mean)

Reflects amplitudes around the average amplitude.

## Complete Grover Circuit (2 qubits example)

```python
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

def grover_circuit():
    qc = QuantumCircuit(2, 2)
    
    # Step 1: Superposition
    qc.h([0, 1])
    
    # Step 2: Oracle (mark |11⟩ as solution)
    qc.cz(0, 1)
    
    # Step 3: Diffusion
    qc.h([0, 1])
    qc.z([0, 1])
    qc.cz(0, 1)
    qc.h([0, 1])
    
    qc.measure([0, 1], [0, 1])
    return qc

# Run it
qc = grover_circuit()
sim = AerSimulator()
result = sim.run(qc, shots=1024).result()
print(result.get_counts())
```

## Real-World Applications

- Database search
- Optimization problems (via reduction)
- Finding collisions
- Quantum machine learning kernels

## Limitations

- Only quadratic speedup (not exponential like Shor's)
- Requires a good oracle
- On NISQ hardware, noise limits how many iterations you can do

## Next

[03-shors-algorithm.md](03-shors-algorithm.md) and [04-variational-algorithms.md](04-variational-algorithms.md)
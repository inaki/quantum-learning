# Deutsch-Jozsa Algorithm

## The Problem

Given a black-box function f:{0,1}ⁿ → {0,1} that is promised to be either:
- **Constant** (always returns 0 or always returns 1)
- **Balanced** (returns 0 for exactly half of inputs, 1 for the other half)

**Classical solution**: In the worst case, you need to query the function 2^(n-1) + 1 times.

**Quantum solution (Deutsch-Jozsa)**: Solved with **one query** using superposition and interference.

## Why This Matters

This was the first algorithm to show exponential speedup over classical methods (for a promise problem). It demonstrates the power of quantum interference.

## The Algorithm (High Level)

1. Prepare n+1 qubits in superposition using Hadamard gates
2. Apply the oracle (black box) that encodes f(x)
3. Apply Hadamard gates again on the first n qubits
4. Measure — if all zeros → constant function; otherwise → balanced

## Intuition

The algorithm uses constructive and destructive interference. For constant functions, all amplitudes reinforce at |0...0⟩. For balanced functions, they cancel out at that state.

## Code (Qiskit)

```python
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def deutsch_jozsa(oracle, n):
    qc = QuantumCircuit(n + 1, n)
    
    # Prepare |-> state on last qubit
    qc.x(n)
    qc.h(n)
    
    # Superposition on input qubits
    qc.h(range(n))
    
    # Apply oracle
    qc.append(oracle, range(n + 1))
    
    # Interference
    qc.h(range(n))
    qc.measure(range(n), range(n))
    
    return qc
```

## Limitations

While theoretically impressive, the problem is artificial. Real-world quantum advantage comes from algorithms like Grover and Shor (and variational algorithms like QAOA/VQE).

## Next

[02-grovers-algorithm.md](02-grovers-algorithm.md)
# Implementing Grover's Algorithm in Qiskit

This is one of the most important hands-on exercises in the course.

## Full Grover Implementation (3 Qubits)

```python
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def grover_oracle(marked_state):
    """Oracle that marks a specific state"""
    n = len(marked_state)
    qc = QuantumCircuit(n)
    
    # Flip phase of marked state
    for i, bit in enumerate(marked_state):
        if bit == '0':
            qc.x(i)
    
    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)
    
    for i, bit in enumerate(marked_state):
        if bit == '0':
            qc.x(i)
    
    return qc

def diffusion_operator(n):
    """Grover diffusion operator"""
    qc = QuantumCircuit(n)
    qc.h(range(n))
    qc.x(range(n))
    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)
    qc.x(range(n))
    qc.h(range(n))
    return qc

# Main Grover circuit
n = 3
marked = '101'  # The state we want to find

qc = QuantumCircuit(n, n)

# Step 1: Superposition
qc.h(range(n))

# Number of iterations: π/4 * sqrt(N)
iterations = 2

for _ in range(iterations):
    # Oracle
    oracle = grover_oracle(marked)
    qc.append(oracle, range(n))
    
    # Diffusion
    diff = diffusion_operator(n)
    qc.append(diff, range(n))

qc.measure(range(n), range(n))

# Simulate
sim = AerSimulator()
result = sim.run(qc, shots=1024).result()
counts = result.get_counts()

print(counts)
plot_histogram(counts)
plt.show()
```

## Expected Result

You should see a very high probability for the marked state `'101'`.

## Exercise

1. Change the marked state and number of qubits
2. Try different numbers of iterations
3. Run on real IBM hardware and observe noise effects

## Next

We'll now introduce PennyLane, which makes variational algorithms and quantum machine learning much easier.
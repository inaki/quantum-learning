# Hello Quantum World with Qiskit

This is your first hands-on lesson with real quantum code.

## Installation

```bash
pip install qiskit qiskit-ibm-runtime qiskit-aer matplotlib
```

## Your First Quantum Circuit

Let's create a simple circuit that puts a qubit in superposition and measures it.

```python
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create a circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate → superposition
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Draw the circuit
print(qc.draw())
```

## Running on a Simulator

```python
# Use the Aer simulator
simulator = AerSimulator()

# Run the circuit 1024 times
result = simulator.run(qc, shots=1024).result()
counts = result.get_counts()

print(counts)           # Example: {'0': 512, '1': 512}
plot_histogram(counts)
plt.show()
```

## Running on Real Quantum Hardware (IBM)

```python
from qiskit_ibm_runtime import QiskitRuntimeService, Sampler

# Save your IBM Quantum token once
# QiskitRuntimeService.save_account(token="YOUR_TOKEN")

service = QiskitRuntimeService()
backend = service.least_busy(simulator=False, operational=True)

sampler = Sampler(backend)
job = sampler.run([qc])
result = job.result()

print(result)
```

## Understanding the Output

When you run a circuit with a Hadamard gate many times, you should see roughly 50% `0`s and 50% `1`s. This is the probabilistic nature of quantum computing.

## Next Steps

In the next lesson we'll build multi-qubit circuits and create entanglement.
# Building Real Quantum Circuits in Qiskit

## Creating Multi-Qubit Circuits

```python
from qiskit import QuantumCircuit

# 3 qubits, 3 classical bits
qc = QuantumCircuit(3, 3)

# Create GHZ state (all qubits entangled)
qc.h(0)
qc.cx(0, 1)
qc.cx(0, 2)

# Measure all qubits
qc.measure([0,1,2], [0,1,2])

print(qc.draw())
```

## Using Quantum Registers

```python
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
qc = QuantumCircuit(qr, cr)

qc.h(qr[0])
qc.cx(qr[0], qr[1])
qc.measure(qr, cr)
```

## Circuit Composition

You can combine smaller circuits:

```python
bell_circuit = QuantumCircuit(2)
bell_circuit.h(0)
bell_circuit.cx(0, 1)

# Add to larger circuit
qc = QuantumCircuit(4)
qc.append(bell_circuit, [0, 1])
```

## Visualization Tools

```python
# Text
print(qc.draw())

# Matplotlib
qc.draw('mpl')

# Text with reverse bits (common in papers)
qc.draw('text', reverse_bits=True)
```

## Using the IBM Quantum Composer (No Code)

While learning, use the visual composer at https://quantum-computing.ibm.com/composer to build circuits visually and export them as Qiskit code.

## Best Practices for App Developers

- Always use `QuantumCircuit` with explicit registers when possible
- Name your qubits and classical bits meaningfully
- Keep circuits small and modular (compose them)
- Use the Aer simulator heavily during development before moving to real hardware

## Next

We'll implement our first real quantum algorithm: Deutsch-Jozsa.
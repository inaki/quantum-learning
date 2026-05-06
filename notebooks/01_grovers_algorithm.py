# %% [markdown]
# # Grover's Algorithm - Interactive Notebook
# 
# This notebook implements Grover's search algorithm step by step.

# %%
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# %% [markdown]
# ## 1. Define the Oracle

# %%
def grover_oracle(marked_state):
    """Create an oracle that marks a specific binary state"""
    n = len(marked_state)
    qc = QuantumCircuit(n)
    
    # Flip qubits where marked_state has '0'
    for i, bit in enumerate(marked_state):
        if bit == '0':
            qc.x(i)
    
    # Multi-controlled Z gate (phase flip)
    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)
    
    # Restore qubits
    for i, bit in enumerate(marked_state):
        if bit == '0':
            qc.x(i)
    
    return qc

# %% [markdown]
# ## 2. Define the Diffusion Operator

# %%
def diffusion(n):
    qc = QuantumCircuit(n)
    qc.h(range(n))
    qc.x(range(n))
    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)
    qc.x(range(n))
    qc.h(range(n))
    return qc

# %% [markdown]
# ## 3. Build the Full Grover Circuit

# %%
def create_grover_circuit(marked_state, iterations=2):
    n = len(marked_state)
    qc = QuantumCircuit(n, n)
    
    # Initialize superposition
    qc.h(range(n))
    
    # Grover iterations
    for _ in range(iterations):
        qc.append(grover_oracle(marked_state), range(n))
        qc.append(diffusion(n), range(n))
    
    qc.measure(range(n), range(n))
    return qc

# %% [markdown]
# ## 4. Run the Algorithm

# %%
marked = '101'          # The state we want to find
iterations = 2

qc = create_grover_circuit(marked, iterations)
print(qc.draw())

# %%
sim = AerSimulator()
result = sim.run(qc, shots=1024).result()
counts = result.get_counts()

print("Measurement results:", counts)
plot_histogram(counts)
plt.show()

# %% [markdown]
# ## 5. Try Different Marked States

# %%
# Experiment with different numbers of qubits and marked states
for state in ['00', '01', '10', '11']:
    qc = create_grover_circuit(state, iterations=1)
    result = sim.run(qc, shots=1024).result()
    print(f"Marked state {state}: {result.get_counts()}")
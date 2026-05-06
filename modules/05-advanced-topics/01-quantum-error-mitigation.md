# Quantum Error Mitigation & Correction

## The NISQ Reality

Current quantum computers (50–1000 qubits) are extremely noisy. Errors occur from:
- Decoherence (loss of quantum state over time)
- Gate errors
- Measurement errors
- Crosstalk between qubits

This is why we are in the **NISQ era** (Noisy Intermediate-Scale Quantum).

## Error Mitigation Techniques (Practical Today)

These techniques don't fully correct errors but reduce their impact:

### 1. Zero-Noise Extrapolation (ZNE)
Run the same circuit at different noise levels and extrapolate to zero noise.

### 2. Probabilistic Error Cancellation
Characterize noise and apply inverse operations.

### 3. Readout Error Mitigation
Calibrate measurement errors and apply a correction matrix.

### 4. Dynamical Decoupling
Insert pulse sequences to reduce decoherence.

## Error Correction (Future)

True quantum error correction requires many physical qubits per logical qubit:
- Surface Code: ~1000 physical qubits per logical qubit
- This is why fault-tolerant quantum computing is still years away

## Practical Advice for Developers

- Use error mitigation when running on real hardware
- Qiskit and PennyLane have built-in mitigation tools
- Start with simulators, then move to real hardware with mitigation
- Keep circuits as shallow as possible

## Code Example (Qiskit Mitigation)

```python
from qiskit_ibm_runtime import QiskitRuntimeService, Sampler
from qiskit_ibm_runtime import Options

options = Options()
options.resilience_level = 1  # Enable basic error mitigation

service = QiskitRuntimeService()
backend = service.least_busy(simulator=False)

sampler = Sampler(backend=backend, options=options)
```

## Key Takeaway

Error mitigation makes near-term quantum computing useful. Error *correction* is what will unlock true quantum advantage at scale.
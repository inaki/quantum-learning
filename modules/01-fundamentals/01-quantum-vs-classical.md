# Module 1: Quantum vs Classical Computing

## Why Quantum Computing Matters for Software Engineers

Classical computers use bits (0 or 1). Quantum computers use **qubits** that can exist in a superposition of 0 and 1 simultaneously.

This isn't just "faster" — it's a fundamentally different model of computation that provides exponential advantages for certain problems.

## Key Differences

| Aspect              | Classical Computer          | Quantum Computer                     |
|---------------------|-----------------------------|--------------------------------------|
| Basic Unit          | Bit (0 or 1)                | Qubit (superposition of 0 and 1)     |
| State Representation| Deterministic               | Probabilistic (until measured)       |
| Operations          | Logic gates (AND, OR, NOT)  | Unitary quantum gates                |
| Parallelism         | Limited by cores            | Exponential via superposition        |
| Best at             | General purpose             | Specific problems (search, factoring, simulation) |

## The Power of Superposition

A classical n-bit register can be in one of 2^n states at a time.

A quantum n-qubit register can be in a superposition of **all 2^n states simultaneously**.

This allows quantum algorithms to explore many possibilities in parallel.

## Important Caveats

- You cannot copy quantum states (no-cloning theorem)
- Measurement destroys superposition
- Quantum computers are extremely noisy today (NISQ era)
- Not all problems benefit from quantum speedups

## When Should You Use Quantum?

Good candidates:
- Combinatorial optimization
- Quantum chemistry / materials simulation
- Certain machine learning kernels
- Cryptanalysis (future)

Poor candidates:
- General web apps
- Most database queries
- Real-time systems

## Next Lesson

[02-qubits-and-superposition.md](02-qubits-and-superposition.md)
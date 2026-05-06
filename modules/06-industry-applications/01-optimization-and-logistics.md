# Industry Applications: Optimization & Logistics

## Why Quantum for Optimization?

Many real-world problems are combinatorial optimization problems that are hard for classical computers:
- Vehicle routing
- Supply chain optimization
- Scheduling (airlines, factories, delivery)
- Portfolio optimization
- Chip design / floor planning

## Quantum Approaches

### QAOA (Quantum Approximate Optimization Algorithm)
Best current candidate for near-term advantage in optimization.

### Quantum Annealing
- D-Wave systems specialize in this
- Good for certain types of optimization problems

## Real Company Examples (2025)

- **BMW** — Using quantum for vehicle configuration optimization
- **Mercedes-Benz** — Battery materials + route optimization
- **Airbus** — Aircraft loading and scheduling
- **DHL / FedEx** — Last-mile delivery optimization research
- **JPMorgan, Goldman Sachs** — Portfolio optimization and risk analysis

## For App Developers

Think about optimization problems inside your apps:

- Delivery / ride-sharing apps → route optimization
- E-commerce → inventory + recommendation optimization
- SaaS tools → resource allocation / scheduling

You can expose quantum solvers as microservices.

## Practical Path

1. Start with small QAOA examples in PennyLane or Qiskit
2. Identify one optimization problem in your domain
3. Prototype a hybrid solution
4. Compare against classical heuristics (simulated annealing, genetic algorithms)

## Limitations

Current quantum optimizers only beat classical methods on very specific, small instances. The real advantage is expected to appear gradually over the next 5–10 years.
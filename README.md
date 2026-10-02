# Discrete Mathematics Using Python

A structured collection of **Python 3 Discrete Mathematics implementations**, covering undergraduate coursework fundamentals through propositional logic, set theory, relations, posets, combinatorics, number theory, group theory, Boolean algebra, and graph theory.

The repository contains **36 implementations** organized into **10 topic-wise directories** using consistent `Pascal_Snake_Case` naming and standard Python 3 with zero external dependencies.

---

## Table of Contents

- [Topics Covered](#topics-covered)
- [Repository Structure](#repository-structure)
- [Execution](#execution)
- [Requirements](#requirements)
- [Local Verification](#local-verification)
- [Author](#author)
- [License](#license)

---

## Topics Covered

- **Logic and Propositions:** Truth tables, compound propositions, logical equivalences, predicates, quantifiers, PDNF, and PCNF.
- **Set Theory:** Finite set operations, Cartesian products, cardinality, set identities, power sets, and inclusion-exclusion.
- **Relations and Functions:** Equivalence relations via adjacency matrices, relation properties, Warshall's transitive closure, function classification, composition, and inverses.
- **Posets and Lattices:** Partial order verification, Hasse diagram cover relations, extremal elements, LUB (join), GLB (meet), and lattice checks.
- **Combinatorics and Recurrence:** Permutations, combinations, Pascal's triangle, Pigeonhole Principle, recurrence solvers, and mathematical induction verification.
- **Number Theory:** Euclidean and Extended Euclidean algorithms, modular exponentiation, modular inverses, and Chinese Remainder Theorem.
- **Group Theory and Algebra:** General Cayley tables, modular groups (`Z_5`, `Z_4`), group axiom verification, and subgroup enumeration.
- **Boolean Algebra:** Boolean expression evaluation and exhaustive verification of Boolean algebra laws.
- **Graph Theory:** Directed, bipartite, and incidence matrices, graph isomorphism, greedy coloring, Eulerian/Hamiltonian analysis, BFS connectivity, and Dijkstra's shortest path.
- **Handshaking Lemma:** Degree-sum verification on general graphs, complete graphs (`K_4`), and disconnected graphs.

---

## Repository Structure

```text
uni-DM-Py/
│
├── Boolean_Algebra/
│   ├── Boolean_Expression_Evaluator.py
│   └── Boolean_Laws_Verification.py
│
├── Combinatorics_And_Recurrence/
│   ├── Mathematical_Induction_Verification.py
│   ├── Permutations_And_Combinations.py
│   ├── Pigeonhole_Principle_Simulation.py
│   └── Recurrence_Relations_Solver.py
│
├── Graph_Theory/
│   ├── Adjacency_Matrix_Bipartite_Graph.py
│   ├── Adjacency_Matrix_Directed_Graph.py
│   ├── Eulerian_And_Hamiltonian_Paths.py
│   ├── Graph_Connectivity_And_Shortest_Path.py
│   ├── Graph_Isomorphism_And_Coloring.py
│   └── Incidence_Matrix_Undirected_Graph.py
│
├── Group_Theory_And_Algebra/
│   ├── Addition_Modulo_5.py
│   ├── Cayley_Table.py
│   ├── Group_Axioms_And_Subgroups.py
│   └── Multiplication_Modulo_4.py
│
├── Handshaking_Lemma/
│   ├── Handshaking_Lemma.py
│   ├── On_Complete_Graph_K4.py
│   └── On_Disconnected_Graph.py
│
├── Logic_And_Propositions/
│   ├── Logical_Equivalence.py
│   ├── Normal_Forms_DNF_CNF.py
│   ├── Predicates_And_Quantifiers.py
│   └── Simple_Compound_Propositions.py
│
├── Number_Theory/
│   ├── Chinese_Remainder_Theorem.py
│   ├── Euclidean_GCD_And_Extended_GCD.py
│   └── Modular_Arithmetic_And_Inverses.py
│
├── Posets_And_Lattices/
│   ├── Hasse_Diagram_And_Poset_Properties.py
│   └── Lattice_Verification_And_Bounds.py
│
├── Relations_And_Functions/
│   ├── Equivalence_Relation_Adjacency_Matrix.py
│   ├── Function_Composition_And_Inverse.py
│   ├── Functions_Injective_Surjective_Bijective.py
│   └── Relations_Properties_And_Closures.py
│
├── Set_Theory/
│   ├── Cartesian_Products_Set_Cardinality.py
│   ├── Inclusion_Exclusion_Principle.py
│   ├── Set_Identities_And_Power_Set.py
│   └── Set_Operations_Finite_Sets.py
│
├── .gitignore
├── LICENSE
├── Makefile
└── README.md
```

---

## Execution

### Run an Individual Script

Linux / macOS:

```bash
python3 Graph_Theory/Graph_Connectivity_And_Shortest_Path.py
```

Windows PowerShell:

```powershell
python .\Graph_Theory\Graph_Connectivity_And_Shortest_Path.py
```

### Verify Syntax Across All Modules

```bash
make check
```

---

## Requirements

- **Python:** Python 3.10 or higher
- **Supported Environments:** Windows, Linux, and macOS

No external libraries are required.

---

## Local Verification

All scripts are self-contained and can be validated locally without external packages:

```bash
# Run syntax verification across all 36 modules
make check

# List all tracked Python modules
make list

# Remove generated __pycache__ directories
make clean

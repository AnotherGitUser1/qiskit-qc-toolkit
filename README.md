# Capabilities
This toolkit allows the simple application of qubit-based electronic struture simulation on classical quantum chemistry problems like bond dissociation curves, geometry optimizations and molecular dynamics simulations by interfacing Qiskit and the Atomic Simulation Environment (ASE) with each other. A demonstration of a MACE machine learning force field (MLFF) trained on energies and forces provided by Qiskit is also shown as an example here as a proof of concept.

# Bond dissociation
Diatomic intermediates of the hydrogen evolution reaction(HER) and the oxygen evolution reaction (OER) are used here for demonstration. They are highly relevant in the field of fuel cells and eletrocatalysis but allow the code to be executed on a classical computer due to their low electron count. Simulating the oxygen molecule can cause a crash if your machine lacks sufficient RAM or take quite long since it has a total of 16 electrons which can be considered a lot in this case. 

![Bond dissociation curve of hydrogen](project_results/H2_dissociation.png)

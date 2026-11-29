# Capabilities
This toolkit allows the simple application of qubit-based electronic struture simulation on classical quantum chemistry problems like bond dissociation curves, geometry optimizations and molecular dynamics simulations by interfacing Qiskit and the Atomic Simulation Environment (ASE) with each other. A demonstration of a MACE machine learning force field (MLFF) trained on energies and forces provided by Qiskit is also shown as an example here as a proof of concept.

# Bond dissociation
Diatomic intermediates of the hydrogen evolution reaction (HER) and the oxygen evolution reaction (OER) are used here for demonstration. They are highly relevant in the field of fuel cells and eletrocatalysis but allow the code to be executed on a classical computer due to their low electron count. Simulating the oxygen molecule can cause a crash if your machine lacks sufficient RAM or take quite long since it has a total of 16 electrons which can be considered a lot in this case. Now let us have a look at the hydrogen bond dissociation!

![Bond dissociation curve of hydrogen](project_results/H2_dissociation_QC.png)

The Hartree-Fock reference was plotted in green here for comparison. We get a nice and clean curve with the quantum computed result (QC) while the green curve drifts at high distances which is very unnatural. This is an expected result. The Restricted Hartree Fock formalism can't deal with the electron pair splitting and it assumes H+ and H- form. The Qiskit result deals with this properly on the other hand.

# Geometry optimization
Finding ionic ground states is one of the most common tasks in computational chemistry and finding it requires repeteadly solving the electronic structure problem while optimizing atomic positions. If we wrap the QC solver into an optimization algorithm like the BFGS from ASE we can use Qiskit to optimize atomic structures instead of using classical methods like DFT, HF etc.
![Geometry optimization of hydrogen](project_results/H2_optimization_comparison.png)

The input was in an unrelaxed state on purpose where the H-H bond was stretched to 1.0 Å. After applying the the optimizer we get a relaxed bond length of 0.74 Å which is exactly the experimental result! (We are off on the third decimal slightly)

# Molecular dynamics
Since the geometry optimization scheme in this toolkit already requests forces from the QC solver we can also use that for molecular dynamics (MD)! We simulate the hydrogen molecule for a time of 50 fs now by letting the QC solver handle the requests from ASE's MD engine. We get a lovely animation from this.
![Molecular dynamics simulation of H2](project_results/H2_MD.gif)

# Capabilities
This toolkit allows the simple application of qubit-based electronic structure simulation on classical quantum chemistry problems like bond dissociation curves, geometry optimizations and molecular dynamics simulations by interfacing Qiskit and the Atomic Simulation Environment (ASE) with each other. A demonstration of a MACE machine learning force field (MLFF) trained on energies and forces provided by Qiskit is also shown as an example here as a proof of concept.

# Bond dissociation
Diatomic intermediates and products of the hydrogen evolution reaction (HER) and the oxygen evolution reaction (OER) are used here for demonstration. They are highly relevant in the field of fuel cells and electrocatalysis but allow the code to be executed on a classical computer due to their low electron count making them good test systems. Simulating the oxygen molecule can cause a crash if your machine lacks sufficient RAM or take quite long since it has a total of 16 electrons which can be considered a lot in this case. Now let us have a look at the hydrogen bond dissociation!

![Bond dissociation curve of hydrogen](project_results/H2_dissociation_QC.png)

The Hartree-Fock reference was plotted in green here for comparison. We get a clean curve with the Qiskit Eigensolver (QC) while the green curve drifts at high distances which is very unnatural. This is an expected result. The Restricted Hartree Fock formalism forces both electron into the same spatial orbital which creates an incorrect description. The Qiskit result deals with this properly on the other hand.

# Geometry optimization
Finding ionic ground states is one of the most common tasks in computational chemistry and finding it requires repeatedly solving the electronic structure problem while optimizing atomic positions. If we wrap the QC solver into an optimization algorithm like the BFGS from ASE we can use Qiskit to optimize atomic structures instead of using classical methods like DFT, HF etc.
![Geometry optimization of hydrogen](project_results/H2_optimization_comparison.png)

The input was in an unrelaxed state on purpose where the H-H bond was stretched to 1.0 Å. After applying the optimizer we get a relaxed bond length of 0.74 Å which is in agreement with the experimental result down to the second decimal! (Error is around 0.005 Å)

# Molecular dynamics
Since the geometry optimization scheme in this toolkit already requests forces from the QC solver we can also use that for molecular dynamics (MD)! We simulate the hydrogen molecule for a time of 50 fs now by letting the QC solver handle the requests from ASE's MD engine. We get a lovely animation from this.

![Molecular dynamics simulation of H2](project_results/H2_MD.gif)

Molecular dynamics is expensive in terms of computational power. Simulations with a meaningful length need millions of electronic ground state calculations. To overcome this limit machine learning force fields have become a popular tool recently. A MACE GNN model was trained on energies and forces provided by the QC solver and then employed on our hydrogen model system. Only ten data points were enough training material for the result below. They were chosen from the MD trajectory we created earlier by extracting a set that maximizes the variety in bond lengths.

![Comparison between Qiskit and MLFF energy predictions during MD](project_results/H2_MLFF_vs_QC.png)

It is actually quite difficult to spot the red Qiskit reference below the green MLFF line since the agreement is excellent here. The MLFF drove the simulation and at each step a Qiskit Eigensolver calculation was done for comparison. The hydrogen molecule is obviously a very simple system that is easy to fit but the concept seems promising. Current quantum computers struggle with large chemical systems. MLFFs can be trained on smaller systems and extrapolate to large scales paving a way around this issue. Good active learning strategies will be essential to make this work for larger systems. Luckily, a lot has been developed for training on DFT data already.

# Try it yourself!
You have to install the Python dependencies first. I recommend creating a new Python environment for this but this is not necessary.
After downloading the repository use
```
pip install -r requirements.txt
```
in your console. This will take care of the dependencies.

Go into the qiskit-qc-toolkit folder. You can execute the bond dissociation, geometry optimization, MD and MLFF test in an arbitrary order if you like.

Executing dissociation_curve.py will create the following files:
  
dissociation.xyz (All structures along the defined bond lengths)  
dissociation.png (The graph showing the HF and QC bond dissociation curve)  
  
  
Executing the geo_opt.py will create:
  
optimized.xyz (The optimized structure file)
  
  
Executing MD.py will create:
  
MD.xyz (The trajectory file)
  
  
Executing the MD_QC_MLFF.py creates:
  
MD.xyz (The MLFF-driven trajectory file)
  
MLFF_vs_QC.png (The graph that compares the energy of MLFF and QC across time)
  
With this you went through all main functionalities!
If you are willing to edit the scripts you can use your own input files for this to investigate other systems. The input parameters are all at the top of each script so they are easy to find.

# Further examples
Here are some more results using more challenging OER intermediates and products. These push the system harder but can be executed in a reasonable time on a strong consumer grade machine.

MD trajectories of other molecules:

![OH MD trajectory](project_results/OH_MD.gif)

![H2O MD trajectory](project_results/H2O_MD.gif)



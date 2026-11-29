# ASE modules
from ase.io import read, write
from ase.optimize import BFGS
# Our custom modules
from QC_solver import QCSolver

# Read the distorted input structure
atoms = read(filename="../xyz_input/H2.xyz", format='xyz')

# Our QC calculator needs a basis, the total charge and total spin
atoms.calc = QCSolver(basis='sto3g', charge=0, spin=0)

# The ASE BFGS is going to pass the structure at each step to our QC solver
dyn = BFGS(atoms)
dyn.run(fmax=0.05, steps=20)

# Write the optimized structure to disk
write(images=atoms, filename="optimized.xyz", format='xyz')
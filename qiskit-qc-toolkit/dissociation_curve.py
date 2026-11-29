# Qiskit modules
from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.algorithms import GroundStateEigensolver
from qiskit_nature.second_q.mappers import ParityMapper
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_algorithms import NumPyMinimumEigensolver
from qiskit_nature.second_q.transformers import FreezeCoreTransformer
# ASE modules
from ase.io import read, write
# Matplotlib
from matplotlib import pyplot as plt
# Our custom modules
from QC_solver import QCSolver
from HF_solver import HFSolver
# Numpy
import numpy as np
# Other
from tqdm import tqdm
import os

# Delete old outputs to avoid appending multiple simulations together in the output
if (os.path.isfile("dissociation.xyz")):

    os.remove("dissociation.xyz")

# Any ASE compatible structure file will work
atoms = read(filename="../xyz_input/H2.xyz", format='xyz')

# The atom indices of the fragments that will be broken apart
# For diatomic molecules this is always '0' and '1'
# You can create dissociation curves for any molecule though in this way
fragment_1 = [0]
fragment_2 = [1]

atoms_frag_1 = atoms[[atom.index for atom in atoms if atom.index in fragment_1]]
atoms_frag_2 = atoms[[atom.index for atom in atoms if atom.index in fragment_2]]

# We set up the range of bond lengths to explore here
distances = np.linspace(0.5, 2.5, 20)
energies_QC = np.zeros((len(distances)))
energies_HF = np.zeros((len(distances)))

# Main cycle starts here.
# We increase the bond length bit by bit and record both
# the HF and QC solution
n = 0

print("Ground states found:")
for distance in tqdm(distances):

   # First move our fragments according to the pre-defined list
   # We use the center of positions as reference here
   # Fragment 1 is set up at the origin of the coordinate system
   # Fragment 2 is moved away relative to that 

   atoms_frag_1.center(about=(0, 0, 0))
   atoms_frag_2.center(about=(distances[n], 0, 0))
   atoms_combined = atoms_frag_1 + atoms_frag_2
   write(images = atoms_combined, filename="dissociation.xyz", format="xyz", append=True)
   # We get out QC energy now
   # We also calculate the HF energy for comparison
   atoms_combined.calc = QCSolver(basis='sto3g', charge=0, spin=0)
   energies_QC[n] = atoms_combined.get_potential_energy()
   atoms_combined.calc = HFSolver(basis='sto3g', charge=0, spin=0)
   energies_HF[n] = atoms_combined.get_potential_energy()
   n = n + 1

# Let's find the dissociation energy
E_ground_state = np.min(energies_QC)
E_dissociated = energies_QC[len(energies_QC) - 1]
E_d = E_dissociated - E_ground_state
print(f"Dissociation energy: {E_d} eV")

# We can plot a bond dissociation curve that compares the HF and QC solution now
plt.plot(distances, energies_QC, color='r', marker='D', label='QC')
plt.plot(distances, energies_HF, color='g', marker='D', label='HF')
plt.legend()
plt.xlabel("Distance[Å]")
plt.ylabel("Total energy[eV]")
plt.savefig("OH_dissociation_QC.png", dpi=300)
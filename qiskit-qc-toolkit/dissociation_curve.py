# Qiskit modules
from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.algorithms import GroundStateEigensolver
from qiskit_nature.second_q.mappers import ParityMapper
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_algorithms import NumPyMinimumEigensolver
from qiskit_nature.second_q.transformers import FreezeCoreTransformer
# Matplotlib
from matplotlib import pyplot as plt
# Numpy
import numpy as np
# Other
from tqdm import tqdm

# We set up the range of bond lengths to explore here
distances = np.linspace(0.7, 2.5, 20)
energies_QC = np.zeros((len(distances)))
energies_HF = np.zeros((len(distances)))

# Main cycle starts here.
# We increase the bond length bit by bit and record both
# the HF and QC solution
n = 0

print("Ground states found:")
for distance in tqdm(distances):

    # Set up atom types/spin/charge according to problem at hand
    driver = PySCFDriver(
       atom='O 0 0 0; H 0 0 ' + str(distances[n]),
       basis='sto3g',
       charge=0,
       spin=1,
       unit=DistanceUnit.ANGSTROM,
       )

    problem = driver.run()

    # Even O2 or OOH* are too demanding for a consumer machine without any simplifications
    # We freeze core electrons to save some qubits
    transformer = FreezeCoreTransformer()
    problem = transformer.transform(problem)
    
    # We get our HF and QC energies here
    energies_HF[n] = problem.reference_energy * 27.2114

    solver = GroundStateEigensolver(
       ParityMapper(),
       NumPyMinimumEigensolver(),
    )

    result = solver.solve(problem)
    energies_QC[n] = result.total_energies[0] * 27.2114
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
plt.hlines(E_ground_state, distances[0], distances[len(distances) - 1], linestyles='--', color='black')
plt.hlines(E_dissociated, distances[0], distances[len(distances) - 1], linestyles='--', color='black')
plt.savefig("OH_dissociation_QC.png", dpi=300)

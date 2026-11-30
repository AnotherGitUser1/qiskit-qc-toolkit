# Qiskit modules
from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.algorithms import GroundStateEigensolver
from qiskit_nature.second_q.mappers import ParityMapper
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_algorithms import NumPyMinimumEigensolver
from qiskit_nature.second_q.transformers import FreezeCoreTransformer
# ASE modules
from ase.calculators.calculator import Calculator, all_changes
# Numpy
import numpy as np

class QCSolver(Calculator):
    implemented_properties = ["energy", "forces"]

    def __init__(self, basis, charge, spin, **kwargs):
        super().__init__(**kwargs)
        self.basis = basis
        self.charge = charge
        self.spin = spin

    def calculate(self, atoms, properties=("energy"), system_changes=all_changes):
        super().calculate(atoms, properties, system_changes)

        # First let us translate the ASE Atoms object into a string that the PySCFDriver understands
        elements = atoms.get_chemical_symbols()
        PySCF_string = ''
        for i in range(len(atoms.positions)):
            PySCF_string += elements[i] + ' ' + str(atoms.positions[i][0]) + ' ' + str(atoms.positions[i][1]) + ' ' + str(atoms.positions[i][2]) + '; '

        # Set up atom types/spin/charge according to problem at hand
        driver = PySCFDriver(
           atom=PySCF_string,
           basis=self.basis,
           charge=self.charge,
           spin=self.spin,
           unit=DistanceUnit.ANGSTROM,
        )

        problem = driver.run()

        # Even O2 or OOH* are too demanding for a consumer machine without any simplifications
        # We freeze core electrons to save some qubits
        transformer = FreezeCoreTransformer()
        problem = transformer.transform(problem)
    
        solver = GroundStateEigensolver(
           ParityMapper(),
           NumPyMinimumEigensolver(),
        )

        # Get total energy
        result = solver.solve(problem)
        E = result.total_energies[0] * 27.2114

        # We are now calculating the forces with the central difference method
        # More sophisticated methods should be used for larger molecules but it will suffice here
        F = np.zeros((len(atoms.positions), 3))
        for i in range(len(atoms.positions)):
            for j in range(3):

                # We need to displace our atom along the coordinate (x/y/z) in both directions and get the total energy first
                atoms_copy = atoms.copy()
                atoms_copy.positions[i][j] = atoms.positions[i][j] + 0.005
                PySCF_string = ''
                for k in range(len(atoms_copy.positions)):
                    PySCF_string += elements[k] + ' ' + str(atoms_copy.positions[k][0]) + ' ' + str(atoms_copy.positions[k][1]) + ' ' + str(atoms_copy.positions[k][2]) + '; '

                driver = PySCFDriver(
                   atom=PySCF_string,
                   basis=self.basis,
                   charge=self.charge,
                   spin=self.spin,
                   unit=DistanceUnit.ANGSTROM,
                    )

                problem = driver.run()

                transformer = FreezeCoreTransformer()
                problem = transformer.transform(problem)
    
                solver = GroundStateEigensolver(
                ParityMapper(),
                NumPyMinimumEigensolver(),
                )

                # Get total energy of +dx displacement
                result = solver.solve(problem)
                energy_plus_dx = result.total_energies[0] * 27.2114

                atoms_copy = atoms.copy()
                atoms_copy.positions[i][j] = atoms.positions[i][j] - 0.005
                PySCF_string = ''
                for k in range(len(atoms_copy.positions)):
                    PySCF_string += elements[k] + ' ' + str(atoms_copy.positions[k][0]) + ' ' + str(atoms_copy.positions[k][1]) + ' ' + str(atoms_copy.positions[k][2]) + '; '

                driver = PySCFDriver(
                   atom=PySCF_string,
                   basis=self.basis,
                   charge=self.charge,
                   spin=self.spin,
                   unit=DistanceUnit.ANGSTROM,
                )

                problem = driver.run()

                transformer = FreezeCoreTransformer()
                problem = transformer.transform(problem)
    
                solver = GroundStateEigensolver(
                ParityMapper(),
                NumPyMinimumEigensolver(),
                )

                # Get total energy of +dx displacement
                result = solver.solve(problem)
                energy_minus_dx = result.total_energies[0] * 27.2114                  

                # With the +dx and -dx energies we can now apply central differences
                F[i][j] = -1 * ((energy_plus_dx - energy_minus_dx) / (0.01))

        self.results = {
            "energy": E,
            "forces": F
        }

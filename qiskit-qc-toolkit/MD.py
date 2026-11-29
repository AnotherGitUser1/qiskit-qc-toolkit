# ASE modules
from ase.io import read, write
from ase.md.bussi import Bussi
from ase.md.velocitydistribution import Stationary, ZeroRotation, MaxwellBoltzmannDistribution
from ase import units
# Our custom modules
from QC_solver import QCSolver
# Others
from tqdm import tqdm
import os

# Remove old trajectory
# Otherwise the code will just append the current run to the old one
if (os.path.isfile("MD.xyz")):

    os.remove("MD.xyz")

# MD settings
dt= 0.5 # fs
T = 300 # K
steps = 100

# Read input and set initial velocities
atoms = read(filename="../project_results/H2_optimized.xyz", format='xyz')
atoms.calc = QCSolver(basis='sto3g', charge=0, spin=0)

MaxwellBoltzmannDistribution(atoms, temperature_K=T)
Stationary(atoms)
ZeroRotation(atoms)

def log():

    write(images=atoms, filename="MD.xyz", format="extxyz", append=True, columns=['symbols', 'positions', 'momenta', 'forces'])
    pbar.update(1)


# Run NVT dynamics
pbar = tqdm(total=steps)
dyn = Bussi(atoms=atoms, timestep=dt*units.fs, temperature_K=T, taut=100*units.fs)
dyn.attach(log)
dyn.run(steps=steps)
pbar.close()
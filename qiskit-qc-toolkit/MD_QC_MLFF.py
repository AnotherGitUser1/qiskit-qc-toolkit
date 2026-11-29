# ASE modules
from ase.io import read, write
from ase.md.bussi import Bussi
from ase.md.velocitydistribution import Stationary, ZeroRotation, MaxwellBoltzmannDistribution
from ase import units
# MACE modules
from mace.calculators import MACECalculator
# Matplotlib
from matplotlib import pyplot as plt
# Numpy
import numpy as np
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
# We use our MACE model as MD driver this time
atoms = read(filename="../project_results/H2_optimized.xyz", format='xyz')
calc_MACE = MACECalculator(model_paths = ["../model/H2.model"], device='cuda', default_dtype='float32')
atoms.calc = calc_MACE

MaxwellBoltzmannDistribution(atoms, temperature_K=T)
Stationary(atoms)
ZeroRotation(atoms)

energy_MLFF = []
energy_QC = []

def log():

    write(images=atoms, filename="MD.xyz", format="extxyz", append=True, columns=['symbols', 'positions', 'momenta', 'forces'])
    energy_MLFF.append(atoms.get_potential_energy())
    #We check our calculation with the QC Solver at each step
    atoms.calc = QCSolver(basis='sto3g', charge=0, spin=0)
    energy_QC.append(atoms.get_potential_energy())
    atoms.calc = calc_MACE
    pbar.update(1)



# Run NVT dynamics
pbar = tqdm(total=steps)
dyn = Bussi(atoms=atoms, timestep=dt*units.fs, temperature_K=T, taut=100*units.fs)
dyn.attach(log)
dyn.run(steps=steps)
pbar.close()

time = np.linspace(0, steps*dt, steps + 1)
plt.plot(time, energy_MLFF, color='r', label="MLFF")
plt.plot(time, energy_QC, color='g', label="QC")
plt.xlabel("time[fs]")
plt.ylabel("Total energy[eV]")
plt.legend()
plt.savefig("H2_MLFF_vs_QC.png", dpi=300)
# ASE modules
from ase.io import read, write
# Numpy
import numpy as np

# We take 10 samples from our QC MD trajectory
all_atoms = read(filename="../project_results/H2_MD.xyz", format='extxyz', index=':')

total_samples = 10

r_vector = np.zeros((len(all_atoms)))
training_candidates = []
training_candidates.append(all_atoms[0])

# We use a simple scheme here
# A system with two atoms is completely defined by the distance between them
# So we just search for a large variety in distances to train a good model
n = 0

for atoms in all_atoms:
    r = atoms.get_distance(0, 1)
    r_vector[n] = r
    n = n + 1



for i in range(total_samples):
    lowest_dissimilarities = np.zeros((len(r_vector)))
    m = 0
    for j in range(len(r_vector)):
        dissimilarities = np.zeros((len(training_candidates)))
        n = 0
        for k in range(len(training_candidates)):
        

            dissimilarities[n] = (abs(r_vector[j] - training_candidates[k].get_distance(0, 1)))
            n = n + 1

        lowest_dissimilarities[m] = np.min(dissimilarities)
        m = m + 1
    best_datapoint = np.argmax(lowest_dissimilarities)
    print(best_datapoint)
    training_candidates.append(all_atoms[best_datapoint])

write(images=training_candidates, filename="training_candidates.xyz", format='extxyz')
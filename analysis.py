import numpy as np
import matplotlib.pyplot as plt

if __name__ == '__main__':
    masses = np.load('./out/masses.npy')
    densities = np.load('./out/densities.npy')

    points_to_sample = 20
    T = masses.shape[0]
    subsampled_mass = np.zeros(shape=(points_to_sample, masses.shape[1]))
    subsampled_dens = np.zeros(shape=(points_to_sample, densities.shape[1]))
    for i in range(points_to_sample):
        idx = (T // points_to_sample) * i
        subsampled_mass[i] = masses[idx]
        subsampled_dens[i] = densities[idx]
    # Normalize mass
    subsampled_mass = subsampled_mass / np.max(subsampled_mass)
    # Settings for use in parameter automation
    max = 6
    min = -10
    scaling_factor = 7
    subsampled_mass = (subsampled_mass * (np.abs(min) + np.abs(max)) * scaling_factor) + min
    with np.printoptions(linewidth=np.inf):
        for c in range(subsampled_mass.shape[1]):
            print(f'Channel {c}:')
            print(f'Mass:\n {np.round(subsampled_mass[:,c], decimals=1)}')
            print(f'Dens:\n{np.round(subsampled_dens[:,c], decimals=1)}')
            print()
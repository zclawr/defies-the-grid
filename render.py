import numpy as np
import matplotlib.pyplot as plt
from collections import deque
import util
import os
import matplotlib
from matplotlib.animation import FFMpegWriter
import argparse

# matplotlib.use('Agg')

def get_neighbors(idx, grid):
    nbors = []
    y,x = idx
    H,W = grid.shape
    for i in range(-1, 1):
        for j in range(-1, 1):
            if i == 0 and j == 0: continue
            if y == 0 and i == -1: continue
            if y == H-1 and i == 1: continue
            if x == 0 and j == -1: continue
            if x == W-1 and j==-1: continue

            if grid[y+i, x+j] == 1:
                nbors.append((y+i,x+j))
    return nbors

def random_dfs_parallel(grids, args, init_seed=42):
    rates = args.rates
    alphas = args.alphas
    fps = args.fps
    # Assumes all grids have the same size
    H,W = grids[0].shape
    curr = np.zeros(shape=(H,W), dtype=np.ubyte)

    one_grid_idxs = []
    all_to_visit_idxs = []

    to_visit = []
    visited = []

    to_visit_idx = np.zeros(shape=(len(grids)), dtype=np.uint64)
    total_to_visit = 0
    total_f = 0

    # Initialize DFS
    for k in range(len(grids)):
        rng = np.random.default_rng(init_seed + k)
        one_grid_idxs.append(np.argwhere(grids[k]==1))
        all_to_visit_idxs.append(np.array(np.arange(0, one_grid_idxs[k].shape[0], 1), dtype=np.uint32))
        rng.shuffle(all_to_visit_idxs[k])

        total_to_visit += all_to_visit_idxs[k].shape[0] - 1
        total_f = max(int(np.ceil((all_to_visit_idxs[k].shape[0] - 1) / rates[k])), total_f)

        to_visit.append(deque())
        visited.append(set())
       
        start_pt = one_grid_idxs[k][all_to_visit_idxs[k][to_visit_idx[k]]]
        idx = (start_pt[0], start_pt[1])
        to_visit[k].append(idx)
        to_visit_idx[k] = 1

    # Initialize animation
    fig, ax = plt.subplots(dpi=300)
    writer = FFMpegWriter(fps=fps, bitrate=1800)
    vmax = np.sum(alphas)
    fcount = 0

    # Initialize analysis objects
    analysis_frames = int(np.ceil(total_f / args.sampling_rate))
    masses = np.zeros(shape=(analysis_frames, len(alphas) * 3 - 1))
    densities = np.zeros(shape=(analysis_frames, len(alphas) * 3 - 1))

    # Step through DFS
    with writer.saving(fig, f"{args.out_directory}animation.mp4", dpi=300):
        while(np.sum(to_visit_idx) < total_to_visit):
            for k in range(len(grids)):
                i = 0
                while(i < rates[k]):
                    added = dfs_step(grids[k], to_visit[k], visited[k])
                    if len(added) == 0: # already visited, try again
                        if to_visit_idx[k] == all_to_visit_idxs[k].shape[0]: # already visited all nodes
                            break
                        start_pt = one_grid_idxs[k][all_to_visit_idxs[k][to_visit_idx[k]]]
                        idx = (start_pt[0], start_pt[1])
                        to_visit[k].append(idx)
                        to_visit_idx[k] += 1
                        continue
                    idx = added[0]
                    curr[idx] += alphas[k]
                    i += 1

            if fcount % args.print_rate == 0:
                print(f'Writing frame {fcount} out of {total_f}')

            # Collect analysis data
            if fcount % args.sampling_rate == 0:
                analysis_idx = fcount // args.sampling_rate
                for i in range(len(np.unique(curr))):
                    val = np.unique(curr)[i]
                    masses[analysis_idx, i] = np.sum(np.where(curr==val))
                for i in range(len(np.unique(curr))):
                    val = np.unique(curr)[i]
                    densities[analysis_idx, i] = masses[analysis_idx, i] / np.sum(np.where(curr==0))

            # Animate frame
            ax.clear()
            if args.with_border:
                ax.imshow(curr, cmap="binary", vmin=0, vmax=vmax, zorder=3, alpha=0.9)
                # Draw grid
                ax.set_xticks(np.arange(-1, W, 4))
                ax.set_yticks(np.arange(-1, H, 4))
                ax.set_axisbelow(True)
                ax.grid(color="black", linewidth=0.25, zorder=1)
            else:
                ax.imshow(curr, cmap="binary", vmin=0, vmax=vmax)
                ax.set_axis_off()
            writer.grab_frame()
            fcount += 1

    plt.close(fig)
    # Save analysis data
    np.save(f'{args.out_directory}masses.npy', masses)
    np.save(f'{args.out_directory}densities.npy', densities)
    # Plot analysis data
    t = np.arange(0, masses.shape[0])
    for i in range(1, masses.shape[1]):
        plt.plot(t, masses[:,i], label=f'{i}')
    plt.legend()
    plt.title('Masses over time')
    plt.savefig(f'{args.out_directory}masses.png')
    plt.close()
    for i in range(1, densities.shape[1]):
        plt.plot(t, densities[:,i], label=f'{i}')
    plt.legend()
    plt.title('Densities over time')
    plt.savefig(f'{args.out_directory}densities.png')
    plt.close()

def dfs_step(grid, to_visit, visited):
    if len(to_visit) == 0:
        return []
    while(len(to_visit) > 0):
        idx = to_visit.pop()
        if idx in visited:
            continue
        break

    if idx in visited: # need to fetch new random point
        return []
    
    visited.add(idx)
    recorded = [idx]

    nbors = get_neighbors(idx, grid)
    for nb in nbors:
        if nb not in visited:
            to_visit.append(nb) 
    return recorded

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', '--in_directory', type=str, default='./in/')
    parser.add_argument('-o', '--out_directory', type=str, default='./out/')
    parser.add_argument('-r', '--rates', type=int, nargs="+", default=[2,2,2])
    parser.add_argument('-a', '--alphas', type=int, nargs="+", default=[1,2,4])
    parser.add_argument('-f', '--fps', type=int, default=60)
    parser.add_argument('-sr', '--sampling_rate', type=int, default=1000)
    parser.add_argument('-pr', '--print_rate', type=int, default=100)
    parser.add_argument('-wb', '--with_border', action='store_true')

    args = parser.parse_args()

    inputs = []
    for f in os.listdir(args.in_directory):
        path = os.path.join(args.in_directory, f)
        print(f'Loading grid {path}')
        inputs.append(util.load(path))

    random_dfs_parallel(inputs, args)


    
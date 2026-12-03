import numpy as np
import matplotlib.pyplot as plt
from collections import deque
import matplotlib.animation as animation
import util
import os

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

def random_dfs(grid, rate, alpha, seed):
    rng = np.random.default_rng(seed)

    sequence = []
    curr = np.zeros_like(grid)

    one_grid_idxs = np.argwhere(grid==1)
    all_to_visit_idxs = np.array(np.arange(0, one_grid_idxs.shape[0], 1), dtype=np.uint32)
    rng.shuffle(all_to_visit_idxs)

    to_visit = deque()
    visited = set()

    to_record = set()

    for i in range(len(all_to_visit_idxs)):
        start_pt = one_grid_idxs[all_to_visit_idxs[i]]
        idx = (start_pt[0], start_pt[1])
        if idx in visited:
            continue
        to_visit.append(idx)

        while(len(to_visit) > 0):
            if len(to_visit) == 0:
                break
            idx = to_visit.pop()

            curr[idx] = 1
            visited.add(idx)
            to_record.add(idx)
            if len(to_record) == rate:
                sequence.append(np.copy(curr))
                print(f'Visited {num_visited} out of {len(all_to_visit_idxs)}')
                to_record = set()

            nbors = get_neighbors(idx, grid)
            for nb in nbors:
                if nb not in visited:
                    to_visit.append(nb) 
            num_visited = len(visited)
    sequence = np.array(sequence)
    return apply_sequence_mask(grid, mask=sequence, factor=alpha)

def apply_sequence_mask(grid, mask, factor=1):
    for t in range(mask.shape[0]):
        mask[t,:,:] = np.bitwise_and(grid, mask[t,:,:]) * factor
    return mask

def parallelize_sequences(sequences):
    maxT = 0
    for sequence in sequences:
        maxT = max(sequence.shape[0], maxT)

    out = np.zeros(shape=(maxT, sequences[0].shape[1], sequences[0].shape[2]))
    for sequence in sequences:
        print(np.unique(sequence))
        T,H,W = sequence.shape
        out[:T,:H,:W] = out[:T,:H,:W] + sequence
        out[T:,:,:] = out[T:,:,:] + sequence[-1,:,:]
    print(np.unique(out))
    return out

if __name__ == '__main__':
    if not os.path.exists('./out/animation.npy'):
        sequence_a = random_dfs(util.load('./out/At8.png'), 64, 1, 42)
        sequence_b = random_dfs(util.load('./out/Bt8.png'), 64, 2, 43)
        sequence_c = random_dfs(util.load('./out/Ct8.png'), 64, 4, 44)
        data = parallelize_sequences([sequence_a, sequence_b, sequence_c])
    
        np.save('./out/animation.npy', data)
        print('Done!')
    else:
        data = np.load('./out/animation.npy')
        print('Loaded!')

    fig, ax = plt.subplots()
    # Initialize with the first frame and fixed color limits
    im = ax.imshow(data[0], cmap="binary", vmin=0, vmax=np.max(data))
    ax.set_axis_off()
    
    def update(frame):
        im.set_array(data[frame])
        ax.set_title(f"Frame {frame}")
        return [im]

    interval = 5 * 60 * 1000 / len(data)
    ani = animation.FuncAnimation(
        fig, update, frames=len(data), interval=interval, blit=True
    )

    ani.save("./out/animation.gif", writer="pillow", fps=60)
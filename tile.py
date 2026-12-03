import numpy as np
import matplotlib.pyplot as plt
import argparse
from PIL import Image
import util

# Expects image to be of shape [H,W] with binary data
def tile(img, size):
    if len(img.shape) != 2:
        print(f'Tiling error: expected image of shape [H,W], received image with {len(img.shape)} dimensions.')
        return
    H,W = img.shape
    tH = H // size
    tW = W // size
    tiled = np.zeros(shape=(tH,tW))
    for i in range(tH-1):
        for j in range(tW-1):
            avg = np.mean(img[i * size : (i+1) * size, j * size : (j + 1) * size])
            tiled[i,j] = 1 if avg >= 0.5 else 0
    print(f'Tiled Image Size: {(tH, tW)}')
    return tiled

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-t', '--tile_size', type=int, default=2)
    parser.add_argument('-f', '--file_path', type=str)
    parser.add_argument('-o', '--output_path', type=str)
    args = parser.parse_args()

    img = util.load(args.file_path)
    tiled = tile(img, args.tile_size)
    util.save(tiled, args.output_path)
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def load(target):
    img = np.array(Image.open(target), dtype=np.uint8)

    # Assume image has been thresholded, process as binary
    grid = np.where(img == 255, 0, 1)[:,:,0].squeeze()
    return grid

def save(image, fname):
    # Assume image is binary, shape is [H,W]
    image = np.array((np.ones_like(image) - image) * 255, np.uint8)
    image = np.repeat(image[:,:,np.newaxis], 3, axis=-1)
    plt.imsave(fname, image)
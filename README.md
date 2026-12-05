# _Six Drones for Six Channels_
## Score Performance and Algorithmic Interpretation
My previous performances of David's scores have more or less adhered to the traditional reading of a score in that they presume the score is to be read as a static plane, in which each point in time during performance can be mapped to fixed locations on the plane. 
For this interpretation, I wanted to go beyond this reading, and incorporate a randomness similar to that which produced the scores to begin with. Through this, I hope to recapitulate the performance as an interplay between human artistic interpretation and the omniscient dictate of stochasticity. 
To begin, I threshold each of David's three scores, and subsample each of them into a fixed size grid. For each grid, I set a new random seed, and carry out a depth-first search (DFS) from randomized search points. I animate the points on the grid as they are discovered by the search over time.
Each grid is given a level, and I use an additive opacity scheme, so that each time the same point is discovered on multiple grids, it is rendered in a darker shade. I found the slow, granular evolution of the search to have a mold-like quality; a spectral circuitry materialized from nothing but the will to power of blind grains of malignant dust.
Each additive level on the grid acts like a channel, saturated by the force of the scores archaic sigils, which grow into a yawning drone from whitewhirring nothing. To render this force into the performance, I sampled the mass (i.e. total grid points discovered) of each additive level across the grid over time, and use it to set the volume over time of a drone. 
_Six drones for six channels_. Finally, the lead guitar performance read the forms and shades emerging on the grid in time, mimicking the transitions from angular to circular, from light to dark, and from sparse to dense, each of which could not be conveyed in a static plane alone. 


## Technical Documentation
[This repository](https://github.com/zclawr/defies-the-grid) contains scripts for subsampling, animating, and analysing binary-thresholded score renders.

``tile.py``: Performs square, or "tiled", subsampling of binary-thresholded image.

**Usage:** ``python tile.py -f INPUT_FILE -o OUTPUT_FILE -t TILE_SIZE``

``render.py``: Renders overlapping scores into a depth-first search (DFS) animation with randomized search points.

**Usage:** ``python render.py -i INPUT_DIR -o OUTPUT_DIR -r DFS_RATES -a LEVELS -wb WITH_BORDER``

``analysis.py``: Subsamples score mass and densities from DFS render for use with automation parameters in score performance.

``util.py``: Contains miscellaneous utility functions (e.g. I/O methods). 
 
 

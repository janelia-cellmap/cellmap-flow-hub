# Affinity Postprocessor

Watershed segmentation using affinity maps with boundary filtering.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `AffinityPostprocessor` class.

## Usage

```python
from cellmap_flow.post.postprocessors import AffinityPostprocessor
import numpy as np

# Create postprocessor
post = AffinityPostprocessor(
    bias=0.0,
    neighborhood="[[1,0,0], [0,1,0], [0,0,1], [3,0,0], [0,3,0], [0,0,3]]"
)

# Apply to affinity maps
data = np.random.rand(6, 100, 100, 100)  # 6 affinity channels
result = post.process(data, chunk_num_voxels=1000000, chunk_corner=[0, 0, 0])
```

## Parameters

- `bias` (float): Bias for filtering boundaries (default: 0.0)
- `neighborhood` (str): JSON array of offset vectors (default: 3-neighborhood)

## Use Cases

- Segmentation from affinity predictions
- Watershed algorithm
- Advanced boundary detection
- Multi-scale segmentation

## Properties

- `is_segmentation`: True
- `num_channels`: 1 (outputs single segmentation map)

## Technical Details

- Uses Mean Weighted Watershed (mwatershed)
- Filters fragments based on mean affinity
- Relabels using Morton order for blockwise consistency
- Supports exact (uint64) or approximate (uint16) IDs

## See Also

- Source: `cellmap_flow/post/postprocessors.py:AffinityPostprocessor`
- Requires: `mwatershed`, `fastremap`, `scipy`

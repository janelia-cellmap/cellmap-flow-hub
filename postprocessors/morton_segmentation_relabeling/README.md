# Morton Segmentation Relabeling

Relabel segmentation based on Morton order for improved ID continuity across blocks.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `MortonSegmentationRelabeling` class.

## Usage

```python
from cellmap_flow.post.postprocessors import MortonSegmentationRelabeling
import numpy as np

# Create postprocessor
post = MortonSegmentationRelabeling(channel=0)

# Apply during blockwise processing
data = np.random.randint(0, 1000, (100, 100, 100))
result = post.process(data, chunk_corner=[0, 0, 0], chunk_num_voxels=100000)
```

## Parameters

- `channel` (int): Channel to relabel (default: 0)

## Use Cases

- Blockwise processing with consistent IDs
- Large-scale segmentation
- Chunked processing
- Morton order encoding for spatial locality

## Properties

- `is_segmentation`: True
- Uses Morton order for ID space filling curves

## Technical Details

- Encodes chunk position via Morton order (Z-order curve)
- Ensures IDs don't conflict across blocks
- Maintains spatial proximity in ID space

## See Also

- Source: `cellmap_flow/post/postprocessors.py:MortonSegmentationRelabeling`
- Requires: `pymorton`, `fastremap`

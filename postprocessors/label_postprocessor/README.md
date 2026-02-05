# Label Postprocessor

Connected component labeling to assign unique IDs to segmented regions.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `LabelPostprocessor` class.

## Usage

```python
from cellmap_flow.post.postprocessors import LabelPostprocessor
import numpy as np

# Create postprocessor
post = LabelPostprocessor(channel=0)

# Apply to binary mask
data = np.random.rand(100, 100, 100) > 0.5
result = post.process(data)  # Each region gets unique ID
```

## Parameters

- `channel` (int): Channel to label (default: 0)

## Use Cases

- Assign unique IDs to each object
- Instance segmentation
- Region counting
- Connected component analysis

## Properties

- `is_segmentation`: True (produces instance segmentation)

## See Also

- Source: `cellmap_flow/post/postprocessors.py:LabelPostprocessor`
- Uses: `scipy.ndimage.label` for connected components

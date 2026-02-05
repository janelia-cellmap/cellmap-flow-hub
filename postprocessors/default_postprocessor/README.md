# Default Postprocessor

Clips values and scales to uint8 range for visualization.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `DefaultPostprocessor` class.

## Usage

```python
from cellmap_flow.post.postprocessors import DefaultPostprocessor
import numpy as np

# Create postprocessor
post = DefaultPostprocessor(
    clip_min=-1.0,
    clip_max=1.0,
    bias=1.0,
    multiplier=127.5
)

# Apply to predictions
data = np.random.randn(100, 100, 100)
result = post.process(data)  # Returns uint8
```

## Parameters

- `clip_min` (float): Minimum clipping value (default: -1.0)
- `clip_max` (float): Maximum clipping value (default: 1.0)
- `bias` (float): Bias value (default: 1.0)
- `multiplier` (float): Scale multiplier (default: 127.5)

## Use Cases

- Prepare predictions for visualization
- Scale float predictions to 8-bit
- Display network outputs
- Visualization preprocessing

## See Also

- Source: `cellmap_flow/post/postprocessors.py:DefaultPostprocessor`

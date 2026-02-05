# Instance Segmentation

Connected components instance labeling.

## Implementation

This postprocessor demonstrates instance segmentation using connected components analysis.

## Usage

```python
import numpy as np
from scipy import ndimage

# Example implementation
def instance_segmentation(data, threshold=0.5, min_size=10):
    # Threshold predictions
    binary = data > threshold
    
    # Label connected components
    labeled, num_features = ndimage.label(binary)
    
    # Filter small objects
    for i in range(1, num_features + 1):
        if np.sum(labeled == i) < min_size:
            labeled[labeled == i] = 0
    
    # Re-label
    labeled, _ = ndimage.label(labeled > 0)
    return labeled

# Apply to predictions
data = np.random.rand(100, 100, 100)
result = instance_segmentation(data, threshold=0.5, min_size=10)
```

## Parameters

- `threshold` (float): Probability threshold (default: 0.5)
- `min_size` (int): Minimum object size in voxels (default: 10)

## Use Cases

- Instance-level segmentation
- Object detection from predictions
- Filtering small artifacts
- Count and measure instances

## See Also

- Uses: `scipy.ndimage.label` for connected components

# Threshold Postprocessor

Binary thresholding to create segmentation masks.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `ThresholdPostprocessor` class.

## Usage

```python
from cellmap_flow.post.postprocessors import ThresholdPostprocessor
import numpy as np

# Create postprocessor
post = ThresholdPostprocessor(threshold=0.5)

# Apply to predictions
data = np.random.rand(100, 100, 100)
result = post.process(data)  # Returns uint8 binary mask
```

## Parameters

- `threshold` (float): Threshold value (default: 0.5)

## Use Cases

- Create binary masks from predictions
- Probability to segmentation conversion
- Simple thresholding-based segmentation
- Foreground/background separation

## Properties

- `is_segmentation`: True (produces segmentation masks)

## See Also

- Source: `cellmap_flow/post/postprocessors.py:ThresholdPostprocessor`

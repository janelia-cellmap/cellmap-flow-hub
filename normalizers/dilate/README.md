# Dilate Normalizer

Morphological dilation using a cube-shaped structuring element.

## Implementation

This normalizer is implemented in `cellmap_flow/norm/input_normalize.py` as the `Dilate` class.

## Usage

```python
from cellmap_flow.norm.input_normalize import Dilate
import numpy as np

# Create normalizer
dilate = Dilate(size=2)

# Apply to data
data = np.random.rand(100, 100, 100)
result = dilate.process(data)
```

## Parameters

- `size` (int): Size of the dilation kernel (default: 1)

## Use Cases

- Expand binary masks or features
- Morphological preprocessing
- Region growing operations

## See Also

- Source: `cellmap_flow/norm/input_normalize.py:Dilate`

# Lambda Postprocessor

Apply custom post-processing using a lambda expression.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `LambdaPostprocessor` class.

## Usage

```python
from cellmap_flow.post.postprocessors import LambdaPostprocessor
import numpy as np

# Create postprocessor with custom expression
post = LambdaPostprocessor(expression="x > 0.5")

# Apply to predictions
data = np.random.rand(100, 100, 100)
result = post.process(data)  # Returns binary result
```

## Parameters

- `expression` (str): Lambda expression (default: "x")
  - Available: `x`, `np.log`, `np.exp`, `np.sqrt`, comparison operators, etc.

## Use Cases

- Custom post-processing operations
- Complex thresholding rules
- Domain-specific transformations
- Multi-step processing chains

## Examples

```python
# Binary thresholding
LambdaPostprocessor(expression="x > 0.5")

# Inversion
LambdaPostprocessor(expression="1 - x")

# Logarithmic scaling
LambdaPostprocessor(expression="np.log(x + 1)")

# Complex logic
LambdaPostprocessor(expression="(x > 0.3) & (x < 0.7)")
```

## See Also

- Source: `cellmap_flow/post/postprocessors.py:LambdaPostprocessor`

# Channel Selection

Select specific channels from multi-channel output.

## Implementation

This postprocessor is implemented in `cellmap_flow/post/postprocessors.py` as the `ChannelSelection` class.

## Usage

```python
from cellmap_flow.post.postprocessors import ChannelSelection
import numpy as np

# Create postprocessor to select channels 0 and 2
post = ChannelSelection(channels="0,2")

# Apply to multi-channel data
data = np.random.rand(5, 100, 100, 100)  # 5 channels
result = post.process(data)  # Returns 2 channels
```

## Parameters

- `channels` (str): Comma-separated channel indices (default: "0")

## Use Cases

- Extract specific channels from predictions
- Reduce output dimensionality
- Focus on relevant predictions
- Multi-output model handling

## Properties

- `num_channels`: Number of selected channels

## Examples

```python
# Select single channel
ChannelSelection(channels="0")

# Select multiple channels
ChannelSelection(channels="0,2,4")

# Select range (if implemented)
ChannelSelection(channels="1,3")
```

## See Also

- Source: `cellmap_flow/post/postprocessors.py:ChannelSelection`

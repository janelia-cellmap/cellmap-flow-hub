"""
Default Postprocessor - Visualization scaling.
"""

import numpy as np


class DefaultPostprocessor:
    """Clips values and scales to uint8 range for visualization."""
    
    def __init__(self, clip_min=-1.0, clip_max=1.0, bias=1.0, multiplier=127.5):
        self.clip_min = float(clip_min)
        self.clip_max = float(clip_max)
        self.bias = float(bias)
        self.multiplier = float(multiplier)
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Scale to uint8."""
        data = data.clip(self.clip_min, self.clip_max)
        data = (data + self.bias) * self.multiplier
        return data.astype(np.uint8)


__all__ = ['DefaultPostprocessor']

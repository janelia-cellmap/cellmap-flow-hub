"""
MinMax Normalizer - Range clipping and normalization.
"""

import numpy as np


class MinMaxNormalizer:
    """Clips values to range and normalizes to [0, 1] with optional inversion."""
    
    def __init__(self, min_value=0.0, max_value=255.0, invert=False):
        self.min_value = float(min_value)
        self.max_value = float(max_value)
        if isinstance(invert, str):
            self.invert = invert.lower() == "true"
        else:
            self.invert = bool(invert)
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Normalize data to [0, 1] range."""
        data = data.clip(self.min_value, self.max_value)
        result = (data - self.min_value) / (self.max_value - self.min_value)
        if self.invert:
            result = 1 - result
        return result.astype(np.float32)


__all__ = ['MinMaxNormalizer']

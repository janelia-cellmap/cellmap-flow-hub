# Standard Normalizer Implementation

import numpy as np

class StandardNormalizer:
    """
    Standard normalization with clipping and scaling.
    """
    def __init__(self, clip_min=-1.0, clip_max=1.0, bias=0.0, multiplier=1.0):
        self.clip_min = clip_min
        self.clip_max = clip_max
        self.bias = bias
        self.multiplier = multiplier
    
    def forward(self, data):
        """
        Apply normalization to input data.
        
        Args:
            data: Input array
        
        Returns:
            Normalized array
        """
        # Clip values
        clipped = np.clip(data, self.clip_min, self.clip_max)
        
        # Scale and bias
        normalized = clipped * self.multiplier + self.bias
        
        return normalized

def get_normalizer(**params):
    """Factory function for CellMapFlow integration"""
    return StandardNormalizer(**params)

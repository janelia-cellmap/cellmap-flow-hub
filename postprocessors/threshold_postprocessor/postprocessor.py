"""
Threshold Postprocessor - Binary thresholding.
"""

import numpy as np


class ThresholdPostprocessor:
    """Binary thresholding to create segmentation masks."""
    
    def __init__(self, threshold=0.5):
        self.threshold = float(threshold)
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply threshold."""
        return (data.astype(np.float32) > self.threshold).astype(np.uint8)


__all__ = ['ThresholdPostprocessor']

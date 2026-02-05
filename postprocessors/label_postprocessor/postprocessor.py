"""
Label Postprocessor - Connected component labeling.
"""

import numpy as np
from scipy.ndimage import label


class LabelPostprocessor:
    """Connected component labeling to assign unique IDs."""
    
    def __init__(self, channel=0):
        self.channel = int(channel)
    
    def process(self, data: np.ndarray, **kwargs) -> np.ndarray:
        """Apply connected components labeling."""
        to_process = data[self.channel]
        to_process, num_features = label(to_process)
        data[self.channel] = to_process
        return data


__all__ = ['LabelPostprocessor']

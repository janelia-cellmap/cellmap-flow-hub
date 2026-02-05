# Instance Segmentation Post-processor

import numpy as np
from scipy import ndimage

class InstanceSegmentation:
    """
    Post-processing for instance segmentation using connected components.
    """
    def __init__(self, threshold=0.5, min_size=10):
        self.threshold = threshold
        self.min_size = min_size
    
    def forward(self, data):
        """
        Apply instance segmentation to prediction.
        
        Args:
            data: Probability map or prediction
        
        Returns:
            Instance segmentation map
        """
        # Threshold the predictions
        binary = data > self.threshold
        
        # Label connected components
        labeled, num_features = ndimage.label(binary)
        
        # Remove small objects
        if self.min_size > 0:
            for i in range(1, num_features + 1):
                if np.sum(labeled == i) < self.min_size:
                    labeled[labeled == i] = 0
            
            # Re-label to get consecutive labels
            labeled, _ = ndimage.label(labeled > 0)
        
        return labeled

def get_postprocessor(**params):
    """Factory function for CellMapFlow integration"""
    return InstanceSegmentation(**params)

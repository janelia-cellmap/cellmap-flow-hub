"""
Channel Selection - Select specific channels from multi-channel output.
"""

import numpy as np


class ChannelSelection:
    """Select specific channels from multi-channel data."""
    
    def __init__(self, channels="0"):
        self.channels = [int(ch.strip()) for ch in str(channels).split(",")]
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Select channels."""
        return data[self.channels, :, :, :]


__all__ = ['ChannelSelection']

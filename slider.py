"""
All slider definitions for later use
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QSlider


class RotationSlider(QSlider):
    """
    Specifically for rotating geometry around the x/y/z axes
    """

    def __init__(self) -> None:
        super().__init__(Qt.Orientation.Horizontal)

        self.setRange(-180, 180)
        self.setValue(0)
        self.setTracking(True)

        self.setSingleStep(1)
        self.setPageStep(15)

        self.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.setTickInterval(15)

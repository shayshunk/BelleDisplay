"""
Bare Event Loop for now, opens window
"""

import sys

from PySide6.QtWidgets import (
    QApplication,  # Application engine, one per programs
    QMainWindow,  # Top level window
    QWidget,  # Generic containers
    QVBoxLayout,  # Stacks children vertically
    QPushButton,  # Clickable widget
    QLabel,  # Static text
)


class MainWindow(QMainWindow):
    """
    Application main window, rest are subclassed
    """

    def __init__(self) -> None:
        # Must hand ownership to Qt to prevent Python from garbage collecting window

        super().__init__()

        self.setWindowTitle("BelleDisplay")
        self.resize(1200, 800)

        # Window must have a main widget that owns everything
        central = QWidget()
        self.setCentralWidget(central)

        # Layout lives in container
        layout = QVBoxLayout(central)

        label = QLabel("Initializating BelleDisplay")
        button = QPushButton("Initalize")

        layout.addWidget(label)
        layout.addWidget(button)

        button.clicked.connect(self._on_button_clicked)

    def _on_button_clicked(self) -> None:
        print("Clicked!")


def main() -> None:
    # Must create application FIRST
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    # Doesn't run until window closes
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

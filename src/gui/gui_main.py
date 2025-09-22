from PyQt6.QtWidgets import QApplication
import sys

from .MainWindow import MainWindow


def start_gui():
    application = QApplication(sys.argv)
    wg = MainWindow()
    wg.show()
    sys.exit(application.exec())
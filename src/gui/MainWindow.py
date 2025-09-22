from PyQt6.QtWidgets import QMainWindow

from gui.BreakReminder import BreakReminder


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.setUI()

    def initUI(self):
        wg = BreakReminder()
        self.setCentralWidget(wg)

    def setUI(self):
        pass


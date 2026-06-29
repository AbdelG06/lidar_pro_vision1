from lidar_ui import VisionPro
from PyQt6.QtWidgets import QApplication
import sys

app = QApplication(sys.argv)

window = VisionPro()
window.show()

sys.exit(app.exec())
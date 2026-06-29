import sys
import numpy as np
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QHBoxLayout,
    QFrame
)
from PyQt6.QtCore import QTimer
import pyqtgraph as pg


class LidarDashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("LIDAR VISION PRO")
        self.resize(1400, 900)

        pg.setConfigOptions(antialias=True)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        # ===== Radar =====
        self.plot = pg.PlotWidget()

        self.plot.setBackground("#111827")
        self.plot.showGrid(x=True, y=True)

        self.plot.setLabel("left", "Y (mm)")
        self.plot.setLabel("bottom", "X (mm)")

        self.plot.setAspectLocked(True)

        self.scatter = pg.ScatterPlotItem(
            pen=pg.mkPen(None),
            brush=pg.mkBrush(0, 255, 255, 220),
            size=8
        )

        self.plot.addItem(self.scatter)

        layout.addWidget(self.plot, 4)

        # ===== Panel =====
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame{
                background:#1f2937;
                border-radius:12px;
            }

            QLabel{
                color:white;
                font-size:16px;
                padding:8px;
            }
        """)

        side = QVBoxLayout(panel)

        title = QLabel("SYSTEM STATUS")
        title.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            color:#00FFFF;
        """)

        self.lbl_points = QLabel("Points : 0")
        self.lbl_objects = QLabel("Objets : 0")
        self.lbl_distance = QLabel("Max Distance : 0 mm")

        side.addWidget(title)
        side.addSpacing(20)
        side.addWidget(self.lbl_points)
        side.addWidget(self.lbl_objects)
        side.addWidget(self.lbl_distance)
        side.addStretch()

        layout.addWidget(panel, 1)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_lidar)
        self.timer.start(100)

    def update_lidar(self):

        angles = np.arange(0, 360)

        ranges = np.ones(360) * 4000

        # Mur
        ranges[20:90] = 2500

        # Colonne
        ranges[150:170] = 1200

        # Table
        ranges[240:280] = 1800

        noise = np.random.normal(0, 20, 360)
        ranges += noise

        x = ranges * np.cos(np.deg2rad(angles))
        y = ranges * np.sin(np.deg2rad(angles))

        spots = [
            {
                'pos': (x[i], y[i])
            }
            for i in range(len(x))
        ]

        self.scatter.setData(spots)

        self.lbl_points.setText(
            f"Points : {len(spots)}"
        )

        self.lbl_objects.setText(
            "Objets : 3"
        )

        self.lbl_distance.setText(
            f"Max Distance : {int(ranges.max())} mm"
        )


app = QApplication(sys.argv)

window = LidarDashboard()
window.show()

sys.exit(app.exec())
import sys
import cv2
import numpy as np

from ultralytics import YOLO

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QFrame
)

from PyQt6.QtGui import (
    QImage,
    QPixmap
)

from PyQt6.QtCore import (
    QTimer,
    Qt
)

import pyqtgraph as pg


class VisionPro(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("LIDAR VISION PRO AI")
        self.resize(1800, 950)

        pg.setConfigOptions(antialias=True)

        print("Chargement YOLOv8m...")

        self.model = YOLO("yolov8m.pt")

        print("YOLO prêt.")

        self.cap = cv2.VideoCapture(0)

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            1280
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            720
        )

        self.setup_ui()

        self.timer = QTimer()
        self.timer.timeout.connect(
            self.update_frame
        )
        self.timer.start(30)

    def setup_ui(self):

        central = QWidget()

        self.setCentralWidget(
            central
        )

        layout = QHBoxLayout(
            central
        )

        # ======================================
        # RADAR
        # ======================================

        self.radar = pg.PlotWidget()

        self.radar.setBackground(
            "#0f172a"
        )

        self.radar.showGrid(
            x=True,
            y=True,
            alpha=0.25
        )

        self.radar.setAspectLocked(
            True
        )

        self.radar.setLabel(
            "left",
            "Distance"
        )

        self.radar.setLabel(
            "bottom",
            "Position"
        )

        self.scatter = pg.ScatterPlotItem(
            size=18,
            brush=pg.mkBrush(
                0,
                255,
                255,
                220
            )
        )

        self.radar.addItem(
            self.scatter
        )

        # ======================================
        # CAMERA
        # ======================================

        self.camera = QLabel()

        self.camera.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.camera.setStyleSheet("""
            background:#111827;
            border-radius:15px;
        """)

        # ======================================
        # PANEL
        # ======================================

        panel = QFrame()

        panel.setStyleSheet("""
            QFrame{
                background:#1f2937;
                border-radius:15px;
            }

            QLabel{
                color:white;
                font-size:16px;
                padding:6px;
            }
        """)

        side = QVBoxLayout(panel)

        title = QLabel(
            "SYSTEM STATUS"
        )

        title.setStyleSheet("""
            color:#00ffff;
            font-size:24px;
            font-weight:bold;
        """)

        self.lbl_objects = QLabel(
            "Objets : 0"
        )

        self.lbl_points = QLabel(
            "Radar points : 0"
        )

        self.lbl_distance = QLabel(
            "Distance : ---"
        )

        self.lbl_model = QLabel(
            "Modele : YOLOv8m"
        )

        side.addWidget(title)

        side.addSpacing(25)

        side.addWidget(
            self.lbl_objects
        )

        side.addWidget(
            self.lbl_points
        )

        side.addWidget(
            self.lbl_distance
        )

        side.addWidget(
            self.lbl_model
        )

        side.addStretch()

        layout.addWidget(
            self.radar,
            3
        )

        layout.addWidget(
            self.camera,
            4
        )

        layout.addWidget(
            panel,
            1
        )

    def update_frame(self):

        ret, frame = self.cap.read()

        if not ret:
            return

        frame = cv2.flip(frame, 1)

        results = self.model(
            frame,
            verbose=False
        )

        spots = []

        detected_count = 0

        height, width = frame.shape[:2]

        for result in results:

            for box in result.boxes:

                confidence = float(
                    box.conf[0]
                )

                if confidence < 0.45:
                    continue

                cls = int(
                    box.cls[0]
                )

                label = self.model.names[
                    cls
                ]

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                detected_count += 1

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"{label} {confidence:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                center_x = (
                    x1 + x2
                ) / 2

                object_height = (
                    y2 - y1
                )

                radar_x = (
                    center_x
                    - width / 2
                ) * 5

                radar_y = max(
                    500,
                    5000
                    - object_height * 15
                )

                spots.append({
                    "pos": (
                        radar_x,
                        radar_y
                    )
                })

        self.scatter.setData(
            spots
        )

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        h, w, ch = rgb.shape

        qimg = QImage(
            rgb.data,
            w,
            h,
            ch * w,
            QImage.Format.Format_RGB888
        )

        pix = QPixmap.fromImage(
            qimg
        )

        self.camera.setPixmap(
            pix.scaled(
                self.camera.width(),
                self.camera.height(),
                Qt.AspectRatioMode.KeepAspectRatio
            )
        )

        self.lbl_objects.setText(
            f"Objets : {detected_count}"
        )

        self.lbl_points.setText(
            f"Radar points : {len(spots)}"
        )

        self.lbl_distance.setText(
            "Distance max : 5 m"
        )

    def closeEvent(self, event):

        self.cap.release()

        event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setStyleSheet("""
        QMainWindow{
            background:#0f172a;
        }
    """)

    window = VisionPro()

    window.show()

    sys.exit(app.exec())

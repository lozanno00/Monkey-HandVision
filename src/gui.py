import os
import cv2
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageQt, ImageDraw, ImageFont
from video_capture import VideoCapture
from hand_detector import HandDetector
from gestures import interpret_gesture

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
IMAGE_MAP = {
    "left": "left.png",
    "right": "right.png",
    "up": "up.png",
    "down": "down.png",
    "center": "open.png",
    "open": "open.png",
    "closed": "closed.png"
}

def ensure_assets():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    # generar placeholders si no existen
    for name in set(IMAGE_MAP.values()):
        path = os.path.join(ASSETS_DIR, name)
        if not os.path.exists(path):
            img = Image.new("RGB", (200, 200), (80, 80, 80))
            d = ImageDraw.Draw(img)
            txt = os.path.splitext(name)[0].upper()
            try:
                fnt = ImageFont.truetype("arial.ttf", 24)
            except:
                fnt = ImageFont.load_default()
            w, h = d.textsize(txt, font=fnt)
            d.text(((200-w)/2, (200-h)/2), txt, font=fnt, fill=(255,255,255))
            img.save(path)

class HandApp(QtWidgets.QWidget):
    def __init__(self, width=640, height=480):
        super().__init__()
        ensure_assets()
        self.width = width
        self.height = height
        self.vcap = VideoCapture(0, width, height)
        self.detector = HandDetector()
        self.setWindowTitle("Monkey-HandVision")
        self.setGeometry(100, 100, width+220, height+40)

        # Layouts
        hbox = QtWidgets.QHBoxLayout()
        vbox = QtWidgets.QVBoxLayout()
        self.setLayout(hbox)

        # Video label
        self.video_label = QtWidgets.QLabel(self)
        self.video_label.setFixedSize(width, height)
        hbox.addWidget(self.video_label)

        # Side image label
        self.side_img_lbl = QtWidgets.QLabel(self)
        self.side_img_lbl.setFixedSize(200, 200)
        vbox.addWidget(self.side_img_lbl)

        # Status label
        self.status = QtWidgets.QLabel("Inicializando...", self)
        vbox.addWidget(self.status)
        hbox.addLayout(vbox)

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self._update_loop)
        self.running = False

    def start(self):
        self.vcap.start()
        self.running = True
        self.timer.start(20)

    def stop(self):
        self.running = False
        self.timer.stop()
        self.vcap.stop()
        QtWidgets.QApplication.quit()

    def _load_side_image_for(self, key):
        fname = IMAGE_MAP.get(key, IMAGE_MAP["center"])
        path = os.path.join(ASSETS_DIR, fname)
        try:
            img = Image.open(path).resize((200,200))
        except:
            img = Image.new("RGB", (200,200), (120,120,120))
        return ImageQt.ImageQt(img)

    def _update_loop(self):
        frame = self.vcap.read()
        if frame is not None:
            results, annotated = self.detector.process(frame, draw=True)
            display = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
            img_pil = Image.fromarray(display)
            qimage = ImageQt.ImageQt(img_pil)
            pixmap = QtGui.QPixmap.fromImage(qimage)
            self.video_label.setPixmap(pixmap)

            gesture_info = None
            if results.multi_hand_landmarks:
                lm = results.multi_hand_landmarks[0]
                pts = self.detector.landmarks_to_pixels(lm, display.shape)
                gesture_info = interpret_gesture(pts, (self.width, self.height))
                txt = f"Pos: {gesture_info['position']}  Fingers: {gesture_info['fingers']}"
                self.status.setText(txt)
                key = gesture_info['position'] or "center"
                if gesture_info['open'] is False:
                    side_key = "closed"
                else:
                    side_key = key if key in IMAGE_MAP else "open"
            else:
                self.status.setText("No hand detected")
                side_key = "center"

            side_img = self._load_side_image_for(side_key)
            self.side_img_lbl.setPixmap(QtGui.QPixmap.fromImage(side_img))

    def run(self):
        self.start()
        app = QtWidgets.QApplication.instance()
        if not app:
            app = QtWidgets.QApplication([])
        self.show()
        app.exec_()

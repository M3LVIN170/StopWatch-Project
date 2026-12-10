import sys

from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

TICK_MS = 10


def format_ms(ms: int) -> str:
    ms = max(0, ms)
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, rem = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{rem // 10:02d}"


def qtime_to_ms(t: QTime) -> int:
    return QTime(0, 0, 0).msecsTo(t)


class Stopwatch1(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stopwatch")
        self.resize(380, 220)
        self.init_state()
        self.build_ui()
        self.connect_signals()
        self.update_buttons()

    def init_state(self):
        self.time = QTime(0, 0, 0)
        self.running = False

    def build_ui(self):
        self.label = QLabel(self.time_text())
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont("Consolas", 36, QFont.Bold))

        self.start_btn = QPushButton("Start")
        self.stop_btn = QPushButton("Stop")
        self.reset_btn = QPushButton("Reset")

        self.buttons_row = QHBoxLayout()
        for btn in (self.start_btn, self.stop_btn, self.reset_btn):
            self.buttons_row.addWidget(btn)

        self.main_layout = QVBoxLayout()
        self.main_layout.addWidget(self.label)
        self.main_layout.addLayout(self.buttons_row)
        self.setLayout(self.main_layout)

    def connect_signals(self):
        self.start_btn.clicked.connect(self.start)
        self.stop_btn.clicked.connect(self.stop)
        self.reset_btn.clicked.connect(self.reset)

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.PreciseTimer)
        self.timer.timeout.connect(self.update_display)

    def start(self):
        if self.running:
            return
        self.timer.start(TICK_MS)
        self.running = True
        self.update_buttons()

    def stop(self):
        if not self.running:
            return
        self.timer.stop()
        self.running = False
        self.update_buttons()

    def reset(self):
        self.timer.stop()
        self.running = False
        self.time = QTime(0, 0, 0)
        self.label.setText(self.time_text())
        self.update_buttons()

    def update_display(self):
        self.time = self.time.addMSecs(TICK_MS)
        self.label.setText(self.time_text())

    def time_text(self) -> str:
        return format_ms(qtime_to_ms(self.time))

    def update_buttons(self):
        self.start_btn.setEnabled(not self.running)
        self.stop_btn.setEnabled(self.running)


def run(window_class):
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = window_class()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    run(Stopwatch1)
import sys

from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtGui import QColor, QFont
from PyQt5.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QPushButton, QVBoxLayout, QWidget,
)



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

FASTEST_COLOR = QColor("#2ecc71")
SLOWEST_COLOR = QColor("#e74c3c")

class Stopwatch2(Stopwatch1):
    def init_state(self):
        super().init_state()
        self.lap_times = []
        self.last_lap_total = 0

    def build_ui(self):
        super().build_ui()
        self.resize(400, 420)
        self.lap_btn = QPushButton("Lap")
        self.buttons_row.addWidget(self.lap_btn)

        self.laps_title = QLabel("Laps:  (เขียว = เร็วสุด, แดง = ช้าสุด)")
        self.lap_list = QListWidget()
        self.lap_list.setFont(QFont("Consolas", 11))
        self.main_layout.addWidget(self.laps_title)
        self.main_layout.addWidget(self.lap_list)

    def connect_signals(self):
        super().connect_signals()
        self.lap_btn.clicked.connect(self.lap)

    def reset(self):
        super().reset()
        self.clear_laps()

    def update_buttons(self):
        super().update_buttons()
        self.lap_btn.setEnabled(self.running)

    def lap(self):
        total = qtime_to_ms(self.time)
        split = total - self.last_lap_total
        if split <= 0:
            return
        self.last_lap_total = total
        self.lap_times.append(split)
        n = len(self.lap_times)
        self.lap_list.addItem(QListWidgetItem(
            f"Lap {n:>2}   +{format_ms(split)}   รวม {format_ms(total)}"))
        self.lap_list.scrollToBottom()
        self.highlight_laps()

    def highlight_laps(self):
        normal = self.palette().color(self.foregroundRole())
        enough = len(self.lap_times) >= 2
        fastest = min(self.lap_times) if enough else None
        slowest = max(self.lap_times) if enough else None
        for i, ms in enumerate(self.lap_times):
            item = self.lap_list.item(i)
            font = item.font()
            if enough and fastest != slowest and ms == fastest:
                item.setForeground(FASTEST_COLOR)
                font.setBold(True)
            elif enough and fastest != slowest and ms == slowest:
                item.setForeground(SLOWEST_COLOR)
                font.setBold(True)
            else:
                item.setForeground(normal)
                font.setBold(False)
            item.setFont(font)

    def clear_laps(self):
        self.lap_list.clear()
        self.lap_times = []
        self.last_lap_total = 0

if __name__ == "__main__":
    run(Stopwatch2)
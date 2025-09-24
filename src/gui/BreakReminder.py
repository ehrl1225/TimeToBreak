import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt6.QtCore import QTimer, QTime, QDateTime
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import QUrl

class BreakReminder(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("쉬는 시간 알림기")
        self.setGeometry(100, 100, 300, 100)

        self.label = QLabel("작동 중... 지정된 시간에 알림이 울립니다.", self)
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

        self.sound = QSoundEffect()
        self.sound.setSource(QUrl.fromLocalFile("./resource/alarm.wav"))
        self.sound.setLoopCount(1)

        self.schedule_next_alert()

    def schedule_next_alert(self):
        now = QTime.currentTime()
        alert_hours = [9, 10, 11, 12, 14, 15, 16, 17]  # 알림이 울릴 시간대
        next_alert = None

        for hour in alert_hours:
            alert_time = QTime(hour, 50)
            if now < alert_time:
                next_alert = alert_time
                break

        if next_alert:
            msecs_until = now.msecsTo(next_alert)
            self.label.setText(f"다음 알림 예정: {next_alert.toString('hh:mm')}")
            QTimer.singleShot(msecs_until, self.trigger_alert)
        else:
            self.label.setText("오늘의 알림이 모두 끝났습니다.")

    def trigger_alert(self):
        self.label.setText(f" 쉬는 시간입니다! 🧘‍♀️")
        self.sound.play()
        QTimer.singleShot(10 * 60 * 1000, self.end_break_alert)

    def end_break_alert(self):
        self.schedule_next_alert()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BreakReminder()
    window.show()
    sys.exit(app.exec())
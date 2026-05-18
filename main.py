import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import QUrl


class Piano(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Фортепиано")
        self.setGeometry(300, 200, 800, 300)

        self.notes = {
            "C": r"notes/noty-do_1.wav",
            "D": "notes/re.wav",
            "E": "notes/mi.wav",
            "F": "notes/fa.wav",
            "G": "notes/sol.wav",
            "A": "notes/lja.wav",
            "B": "notes/si.wav",
        }  # P.S. всё исправил, все недочёты исправил, файлы скачал

        self.key_map = {
            Qt.Key.Key_A: "C",
            Qt.Key.Key_S: "D",
            Qt.Key.Key_D: "E",
            Qt.Key.Key_F: "F",
            Qt.Key.Key_G: "G",
            Qt.Key.Key_H: "A",
            Qt.Key.Key_J: "B",
        }

        self.sounds = {}

        for note, path in self.notes.items():
            sound = QSoundEffect()
            sound.setSource(QUrl.fromLocalFile(path))
            sound.setVolume(0.5)
            self.sounds[note] = sound

        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()

        for note in self.notes:
            btn = QPushButton(note)
            btn.setFixedSize(90, 220)

            btn.clicked.connect(lambda checked, n=note: self.play_note(n))

            btn.setStyleSheet("""
                QPushButton {
                    background-color: white;
                    border: 2px solid black;
                    color: black;
                    font-size: 20px;
                }

                QPushButton:pressed {
                    background-color: lightgray;
                }
            """)

            layout.addWidget(btn)

        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)

        self.setLayout(main_layout)

    def play_note(self, note):
        self.sounds[note].play()

    def keyPressEvent(self, event):
        key = event.key()

        if key in self.key_map:
            note = self.key_map[key]
            self.play_note(note)


app = QApplication(sys.argv)

window = Piano()
window.show()

sys.exit(app.exec())

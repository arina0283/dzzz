from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
import random

app = QApplication([])

window = QWidget()
window.resize(400, 400)
window.setWindowTitle("Prize Generator")

label_title = QLabel("Твой приз:")
label_result = QLabel("?")

button = QPushButton("Получить приз 🎁")

layout = QVBoxLayout()
layout.addWidget(label_title)
layout.addWidget(label_result)
layout.addWidget(button)

def generate_prize():
    number = random.randint(1, 100)

    if number <= 50:
        prize = "Планшет"
    elif number <= 75:
        prize = "Наушники"
    elif number <= 90:
        prize = "Телефон"
    elif number <= 98:
        prize = "Ноутбук"
    else:
        prize = " ГЛАВНЫЙ ПРИЗ: поездка в любую страну"

    label_result.setText(f"{number} → {prize}")

button.clicked.connect(generate_prize)

window.setLayout(layout)
window.show()
app.exec()
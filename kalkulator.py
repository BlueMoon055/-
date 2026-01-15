from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QLineEdit, QHBoxLayout, QListWidget

def click():
    text = num1.text()
    write.setText(str(text))

app = QApplication([]) #создание объекта-приложения
main_win = QWidget() #создание объекта-окна
main_win.resize(400, 500) #задать размеры окна
main_win.setWindowTitle('калькулятор') #задать название окну
main_win.show() #сделать объект-окно видимым

delete = QPushButton('<-')
num1 = QPushButton('1')
num2 = QPushButton('2')
num3 = QPushButton('3')
num4 = QPushButton('4')
num5 = QPushButton('5')
num6 = QPushButton('6')
num7 = QPushButton('7')
num8 = QPushButton('8')
num9 = QPushButton('9')
num0 = QPushButton('0')
ac = QPushButton('AC')
r = QPushButton('=')
y = QPushButton('*')
m = QPushButton('-')
p = QPushButton('+')
d = QPushButton('/')
write = QLineEdit()

main_line = QVBoxLayout() #создание вертикальной направляющей линиии(главная)
h_line1 = QHBoxLayout() #создание горизонтальной линии
h_line2 = QHBoxLayout()
h_line3 = QHBoxLayout()
h_line4 = QHBoxLayout()
h_line5 = QHBoxLayout()

h_line1.addWidget(write, alignment=Qt.AlignCenter) #добавление виджета на линию
h_line1.addWidget(delete, alignment=Qt.AlignCenter)
h_line2.addWidget(num1, alignment=Qt.AlignCenter)
h_line2.addWidget(num2, alignment=Qt.AlignCenter)
h_line2.addWidget(num3, alignment=Qt.AlignCenter)
h_line2.addWidget(p, alignment=Qt.AlignCenter)
h_line3.addWidget(num4, alignment=Qt.AlignCenter)
h_line3.addWidget(num5, alignment=Qt.AlignCenter)
h_line3.addWidget(num6, alignment=Qt.AlignCenter)
h_line3.addWidget(m, alignment=Qt.AlignCenter)
h_line4.addWidget(num7, alignment=Qt.AlignCenter)
h_line4.addWidget(num8, alignment=Qt.AlignCenter)
h_line4.addWidget(num9, alignment=Qt.AlignCenter)
h_line4.addWidget(y, alignment=Qt.AlignCenter)
h_line5.addWidget(ac, alignment=Qt.AlignCenter)
h_line5.addWidget(num0, alignment=Qt.AlignCenter)
h_line5.addWidget(r, alignment=Qt.AlignCenter)
h_line5.addWidget(d, alignment=Qt.AlignCenter)

main_line.addLayout(h_line1)
main_line.addLayout(h_line2)
main_line.addLayout(h_line3)
main_line.addLayout(h_line4)
main_line.addLayout(h_line5)

main_win.setLayout(main_line) #загрузка заполненной линии на окно приложения

num1.clicked.connect(click)

app.exec_() #оставлять приложение активным
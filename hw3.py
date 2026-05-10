import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Мое приложение")
        
        self.label = QLabel("Текст появится здесь")
        self.line_edit = QLineEdit()
        self.button_update = QPushButton("Обновить метку")
        self.button_close = QPushButton("Закрыть")
        
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.line_edit)
        layout.addWidget(self.button_update)
        layout.addWidget(self.button_close)
        
        self.setLayout(layout)
        
        self.button_update.clicked.connect(self.update_label)
        self.button_close.clicked.connect(self.close)
    
    def update_label(self):
        text = self.line_edit.text()
        self.label.setText(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec())
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QGridLayout, QPushButton, QLineEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class Calculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setFixedSize(350, 450)
        
        # Central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFont(QFont("Arial", 24))
        self.display.setStyleSheet("""
            QLineEdit {
                border: 2px solid #333;
                border-radius: 5px;
                padding: 10px;
                background-color: #f0f0f0;
                color: #000;
            }
        """)
        self.display.setText("0")
        main_layout.addWidget(self.display)
        
        # Button layout
        button_layout = QGridLayout()
        button_layout.setSpacing(5)
        
        # Button styles - all blue
        button_style = """
            QPushButton {
                border: 2px solid #333;
                border-radius: 5px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
                background-color: #4A90E2;
                color: white;
            }
            QPushButton:hover {
                background-color: #357ABD;
            }
            QPushButton:pressed {
                background-color: #2E6DA4;
            }
        """
        
        operator_style = """
            QPushButton {
                border: 2px solid #333;
                border-radius: 5px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
                background-color: #4A90E2;
                color: white;
            }
            QPushButton:hover {
                background-color: #357ABD;
            }
            QPushButton:pressed {
                background-color: #2E6DA4;
            }
        """
        
        clear_style = """
            QPushButton {
                border: 2px solid #333;
                border-radius: 5px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
                background-color: #4A90E2;
                color: white;
            }
            QPushButton:hover {
                background-color: #357ABD;
            }
            QPushButton:pressed {
                background-color: #2E6DA4;
            }
        """
        
        # Calculator state
        self.current = "0"
        self.previous = None
        self.operation = None
        self.new_number = True
        
        # Button definitions: (text, row, col, rowspan, colspan, style)
        buttons = [
            ("C", 0, 0, 1, 1, clear_style),
            ("CE", 0, 1, 1, 1, clear_style),
            ("⌫", 0, 2, 1, 1, button_style),
            ("÷", 0, 3, 1, 1, operator_style),
            ("7", 1, 0, 1, 1, button_style),
            ("8", 1, 1, 1, 1, button_style),
            ("9", 1, 2, 1, 1, button_style),
            ("×", 1, 3, 1, 1, operator_style),
            ("4", 2, 0, 1, 1, button_style),
            ("5", 2, 1, 1, 1, button_style),
            ("6", 2, 2, 1, 1, button_style),
            ("-", 2, 3, 1, 1, operator_style),
            ("1", 3, 0, 1, 1, button_style),
            ("2", 3, 1, 1, 1, button_style),
            ("3", 3, 2, 1, 1, button_style),
            ("+", 3, 3, 1, 1, operator_style),
            ("±", 4, 0, 1, 1, button_style),
            ("0", 4, 1, 1, 1, button_style),
            (".", 4, 2, 1, 1, button_style),
            ("=", 4, 3, 1, 1, operator_style),
        ]
        
        # Create and add buttons
        for text, row, col, rowspan, colspan, style in buttons:
            button = QPushButton(text)
            button.setStyleSheet(style)
            button.clicked.connect(lambda checked, t=text: self.on_button_click(t))
            button_layout.addWidget(button, row, col, rowspan, colspan)
        
        main_layout.addLayout(button_layout)
        
    def on_button_click(self, text):
        if text.isdigit() or text == ".":
            self.input_number(text)
        elif text in ["+", "-", "×", "÷"]:
            self.input_operator(text)
        elif text == "=":
            self.calculate()
        elif text == "C":
            self.clear_all()
        elif text == "CE":
            self.clear_entry()
        elif text == "⌫":
            self.backspace()
        elif text == "±":
            self.toggle_sign()
    
    def input_number(self, digit):
        if self.new_number:
            self.current = digit if digit != "." else "0."
            self.new_number = False
        else:
            if digit == "." and "." in self.current:
                return
            self.current = self.current + digit
        self.update_display()
    
    def input_operator(self, op):
        if self.previous is not None and not self.new_number:
            self.calculate()
        
        self.previous = float(self.current)
        self.operation = op
        self.new_number = True
    
    def calculate(self):
        if self.previous is None or self.operation is None:
            return
        
        current_num = float(self.current)
        
        if self.operation == "+":
            result = self.previous + current_num
        elif self.operation == "-":
            result = self.previous - current_num
        elif self.operation == "×":
            result = self.previous * current_num
        elif self.operation == "÷":
            if current_num == 0:
                self.display.setText("Error")
                self.clear_all()
                return
            result = self.previous / current_num
        
        # Format result
        if result.is_integer():
            self.current = str(int(result))
        else:
            self.current = str(result)
        
        self.update_display()
        self.previous = None
        self.operation = None
        self.new_number = True
    
    def clear_all(self):
        self.current = "0"
        self.previous = None
        self.operation = None
        self.new_number = True
        self.update_display()
    
    def clear_entry(self):
        self.current = "0"
        self.new_number = True
        self.update_display()
    
    def backspace(self):
        if len(self.current) > 1 and not self.new_number:
            self.current = self.current[:-1]
        else:
            self.current = "0"
            self.new_number = True
        self.update_display()
    
    def toggle_sign(self):
        if self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
            self.update_display()
    
    def update_display(self):
        # Limit display length
        display_text = self.current
        if len(display_text) > 15:
            try:
                num = float(display_text)
                display_text = f"{num:.10g}"
            except:
                pass
        self.display.setText(display_text)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    calculator = Calculator()
    calculator.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()


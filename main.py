import sys
import json
import os
from PyQt6.QtWidgets import QApplication, QWidget, QTextEdit, QVBoxLayout, QHBoxLayout, QFrame, QPushButton
from PyQt6.QtCore import Qt, QPoint

class MintyNote(QWidget):
    def __init__(self):
        super().__init__()
        
        # 1. Window Setup
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground) # rounded corners
        self.resize(300, 300)
        
        # 2. Main Layout
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)
        
        # 3. Custom Title Bar (The "Draggable" area)
        self.title_bar = QFrame()
        self.title_bar.setFixedHeight(30)
        self.title_bar.setStyleSheet("background-color: #45b6ff; border-top-left-radius: 10px; border-top-right-radius: 10px;")
        
        # 4. Text Area
        self.editor = QTextEdit()
        self.editor.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                border: none;
                border-bottom-left-radius: 10px;
                border-bottom-right-radius: 10px;
                padding: 10px;
                font-size: 16px;
                color: #000000;
            }
        """)
        
        self.layout.addWidget(self.title_bar)
        self.layout.addWidget(self.editor)
        self.setLayout(self.layout)

        # Variables for movement
        self.old_pos = None

    # --- DRAGGING LOGIC ---
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()
            # Start "Ghost" animation (fade out slightly)
            self.setWindowOpacity(0.85)

    def mouseMoveEvent(self, event):
        if self.old_pos is not None:
            delta = QPoint(event.globalPosition().toPoint() - self.old_pos)
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self.old_pos = None
        # End "Ghost" animation (fade back in)
        self.setWindowOpacity(1.0)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    note = MintyNote()
    note.show()
    sys.exit(app.exec())
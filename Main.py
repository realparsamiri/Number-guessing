import sys
import random
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *
class Main_class(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("حدس عدد بین 1 تا 10")
        
      
        self.setMinimumSize(300,300)
        
        self.initUI()
        self.Layout()
    def initUI(self):

       
        self.central_widget=QWidget()
        self.setCentralWidget(self.central_widget)
        self.label=QLabel(self)
        self.label.setText(" حدس عدد بین 1 تا 10")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        
        self.guess=QLineEdit(self)
        self.guess.setObjectName("guess")
        self.guess.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.answer=QLineEdit(self)
        self.answer.setText("جواب")
        self.answer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.answer.setReadOnly(True)
        self.answer.setObjectName("guess")

        self.answerbtn=QPushButton(self,text="پاسخ دادن")
        self.answerbtn.clicked.connect(self.generate_random_num)
        self.answerbtn.setObjectName("btn")

        self.setStyleSheet("""
        #label{
           font-weight:bold;
           font-size:14pt;
         }
        #guess{
        background:#101010;
         margin-bottom:30px; 
         padding:10px;  
        font-weight:bold;
        font-size:14pt;   
         }              
                             
         #btn{
          padding:10px; 
           font-weight:bold;
           font-size:14pt;   
            background:#0077ff;             
          }  
         #btn::hover{
         background:#3091ff; 
         }                                  

""")

    def Layout(self):
        GridLayout=QGridLayout()
        self.central_widget.setLayout(GridLayout)
        GridLayout.addWidget(self.label,1,1)
        GridLayout.addWidget(self.guess,2,1)
        GridLayout.addWidget(self.answer,3,1)
        GridLayout.addWidget(self.answerbtn,4,1)

    def generate_random_num(self):
        number=random.randint(1,10)
        self.answer.setText(f"جواب : {number}")
        user_guess=int(self.guess.text())
        print(user_guess)

        if number==user_guess:
            self.answer.setText(f"آفرین جواب : {number}")
        else:
            self.answer.setText(f"اشتباه جواب دادی : {number}")
            self.guess.setText(f" ")
        
def main_window():
    app = QApplication(sys.argv)
    window = Main_class()
    window.show()
    sys.exit(app.exec())
if __name__ == "__main__":
    main_window()

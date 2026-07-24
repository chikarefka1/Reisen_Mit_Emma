from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMainWindow

# Ja
def ja():
    windows.setMenuWidget(windows.page)

# nein
def nein():
    windows.close()

#b3
def b3():
    windows.R.setText("Okay, dann los !")

#b4
def b4():
    windows.setMenuWidget(windows.page_2)
    
#radio1
def radio1():
    if (windows.R1.isChecked()==True):
        windows.RR1.setText("Großartig! Das ist Richtig!")
    else:
        windows.RR1.setText("Ach nein! Das ist Falsch.")

#b5
def b5():
    windows.setMenuWidget(windows.page_3)

#radio2
def radio2():
    if (windows.R6.isChecked()==True):
        windows.RR1_2.setText("Toll! Das ist Richtig!")
    elif (windows.R4.isChecked()==True)or(windows.R5.isChecked()==True)or(windows.R7.isChecked()==True):
        windows.RR1_2.setText("Leider nein! Das ist Falsch.")

#b6
def b6():
    windows.setMenuWidget(windows.page_4)

#b6b
def b6b():
    windows.slideToPreviousWidget()
    
#b7
def b7():
    windows.setMenuWidget(windows.page_5)
    
#b7b
def b7b():
    windows.setMenuWidget(windows.setMenuWidget()-1)

#spinbox
def spinbox():
    SB=int(windows.SB.text())
    if SB==2:
        windows.RR2.setText("Richtig!")
        windows.RR2_2.setText("Intelligente Schüler!")
    else:
        windows.RR2.setText("Ach nein!")
        windows.RR2_2.setText("Versuchen Sie es erneut!")
    
#b8
def b8():
    windows.setMenuWidget(windows.page_6)

#b8b
def b8b():
    windows.setMenuWidget(windows.setMenuWidget()-1)

#check
def check():
    A=windows.A.text()
    B=windows.B.text()
    C=windows.C.text()
    D=windows.D.text()
    E=windows.E.text()
    if A=="A":
        windows.r1.setText("✅")
    else:
        windows.r1.setText("❎")
    if B=="B":
        windows.r2.setText("✅")
    else:
        windows.r2.setText("❎")
    if C=="C":
        windows.r3.setText("✅")
    else:
        windows.r3.setText("❎")
    if D=="D":
        windows.r4.setText("✅")
    else:
        windows.r4.setText("❎")
    if E=="E":
        windows.r5.setText("✅")
    else:
        windows.r5.setText("❎")
        
    if (A=="A")and(B=="B")and(C=="C")and(D=="D")and(E=="E"):
        windows.RR3.setText("Perfekt! Das ist Richtig!")
    else:
        windows.RR3.setText("Versuchen es noch einmal!")
    
#b9
def b9():
    windows.setMenuWidget(windows.page_7)

#b10
def b10():
    windows.setMenuWidget(windows.page_8)
    
#b3_2
def b3_2():
    windows.RR4.setText("Danke !")
    windows.RR4_2.setText("Lass uns gehen!")
    
#checkbox
def checkbox():
    if (windows.checkBox.isChecked()==False)and(windows.checkBox_2.isChecked()==True)and(windows.checkBox_3.isChecked()==True)and(windows.checkBox_4.isChecked()==False):
        windows.RR5.setText("Ja! Sie sind so schlau!")
    else:
        windows.RR5.setText("Versuchen Sie es bitte noch einmal!")
    
#b11
def b11():
    windows.setMenuWidget(windows.page_9)
    
#final
def final():
    L=windows.lineEdit.text()
    if (L!=""):
        windows.RF.setText("Okay !!")

#b12
def b12():
    windows.close()
    


# PP
app = QApplication([])
windows = loadUi("MainWindow.ui")
windows.stackedWidget.setCurrentWidget(windows.page)
windows.show()
windows.B1.clicked.connect(ja)
windows.B2.clicked.connect(nein)
windows.B3.clicked.connect(b3)
windows.B4.clicked.connect(b4)
windows.B5.clicked.connect(b5)
windows.B5_2.clicked.connect(radio1)
windows.B6.clicked.connect(b6)
windows.B6_2.clicked.connect(radio2)
windows.B7.clicked.connect(b7)
windows.B6_4.clicked.connect(spinbox)
windows.B8.clicked.connect(b8)
windows.B6_5.clicked.connect(check)
windows.B9.clicked.connect(b9)
windows.B10.clicked.connect(b10)
windows.B3_2.clicked.connect(b3_2)
windows.B11.clicked.connect(b11)
windows.B6_6.clicked.connect(checkbox)
windows.B12.clicked.connect(b12)
app.exec_()

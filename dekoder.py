from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextBrowser, QTextEdit, QFileDialog, QPushButton, QHBoxLayout, QSizePolicy, QMessageBox
from time import sleep
import codecs

app = QApplication([])
main_min = QWidget()
main_min.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
# main_min.resize(600,500)
main_min.setWindowTitle("bloknott2.0")

text_input = QTextEdit()
# text_input.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
# text_input.resize()



#NEW BTNS
btn_to_utf8 = QPushButton("UTF-8")
btn_to_win1251 = QPushButton("WIN1251")
btn_to_ascii = QPushButton("ASCII")
dec_line = QVBoxLayout()
dec_line.addWidget(btn_to_utf8)
dec_line.addWidget(btn_to_win1251)
dec_line.addWidget(btn_to_ascii)

prt_decode_text = QTextBrowser()

convert_btn = QPushButton("Convert")

save_btn = QPushButton("Save")
open_btn = QPushButton("Open")
v_line = QVBoxLayout()
v2_line = QVBoxLayout()
h_line = QHBoxLayout()
h2_line = QHBoxLayout()

v2_line.addWidget(prt_decode_text)
v_line.addWidget(text_input)  #v_line.addWidget(text_input, alignment = Qt.AlignCenter)
# v_line.addWidget(text_input, stretch=2)
h_line.addStretch(1)
h_line.addWidget(save_btn, alignment=Qt.AlignCenter)
h_line.addWidget(open_btn, alignment=Qt.AlignCenter)
h_line.addWidget(convert_btn,alignment=Qt.AlignCenter)
h_line.addStretch(1)
# v_line.setStretchFactor(text_input, 4)
v_line.addLayout(h_line)
v_line.setContentsMargins(10, 10, 10, 10)

# h_line.addLayout(dec_line)
h2_line.addLayout(v_line)
h2_line.addLayout(v2_line)
main_min.setLayout(h2_line)
name = ""
def save():
    # sleep(5)
    global name
    try:
        save_menu = QFileDialog()
        t_text_input = text_input.toPlainText()
        # save_menu.show()
        # way = save_menu.getExistingDirectory()
        if name:
            with codecs.open(name[0], 'w', 'utf-8') as file:
                file.write(t_text_input)
                # t_text_input = text_input.setPlainText(st)
        else:
            name = save_menu.getSaveFileName()
            with codecs.open(name[0], 'w', 'utf-8') as file:
                file.write(t_text_input)
                # t_text_input = text_input.setPlainText(st)
    except Exception as e:
        error_msg = QMessageBox()
        error_msg.setText(f"ERROR: {e}")
        error_msg.exec_()
        # error_msg.show()
        print(f"ERROR: {e}")
         

    # save_menu.close()
def open():
    
    try:
        save_menu = QFileDialog()
        global name
        name = save_menu.getOpenFileName()
        # with open(name[0], 'r', encoding='utf-8') as file:
        #     st = file.read()
        #     text_input.toPlainText(st)
        mode = 'r'
        with codecs.open(name[0], mode,'utf-8') as file:
            content = file.read()
            text_input.setPlainText(content)
            # mode = 'a'
        # with codecs.open(name[0], 'w','utf-8') as file:
            
                      
    except Exception as e:
                error_msg = QMessageBox()
                error_msg.setText(f"ERROR: {e}")
                error_msg.exec_()
                # error_msg.show()
                print(f"ERROR: {e}")


open_btn.clicked.connect(open)
save_btn.clicked.connect(save)

# h_line.setStretchFactor(v_line, 4)


main_min.show()
app.exec_()


# decoder
# aiAPI
# mermaid


# text = b'Hello World'  # байты
# decoded_text = codecs.decode(text, 'utf-8')  # декодирование
# encoded_text = codecs.encode('Привет', 'utf-8')  # кодирование




# DEPRECATED
# from pygame import *
# while True:
#     for e in event.get():
#         if e.type == QUIT:
#             save()
# self.add_flight_btn.clicked.connect(lambda:self.open_add_flight_func())


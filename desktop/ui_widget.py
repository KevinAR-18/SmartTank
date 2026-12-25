# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'widgetBPGYZa.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import images_rc
import sys, os

class Ui_Form(object):
    def setupUi(self, Form):
            
        font_paths = [
            "font\\ARIAL.TTF",
            "font\\GOBOLD UPLOW.OTF", 
            "font\\ALTEHAASGROTESKREGULAR.TTF",
            "font\\MONDAPICK.TTF",
            "font\\FRAMDCN.TTF"
        ]
        
        absolute_font_paths = [self.resource_path(font) for font in font_paths]
        # Muat semua font
        self.font_families = self.load_custom_fonts(absolute_font_paths)
        
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1280, 720)
        Form.setMinimumSize(QSize(1280, 720))
        Form.setMaximumSize(QSize(1920, 1080))
#         Form.setStyleSheet(u"#drop_shadow_frame {\n"
# "    background-color: rgb(205, 216, 224);\n"
# "    background-image: url(:/images/Background.jpg); \n"
# "    background-repeat: no-repeat;\n"
# "    background-position: center;\n"
# "	background-size: cover; /* Buat gambar memenuhi seluruh frame */\n"
# "\n"
# "}")
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.drop_shadow_frame = QFrame(Form)
        self.drop_shadow_frame.setObjectName(u"drop_shadow_frame")
        self.drop_shadow_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.drop_shadow_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.drop_shadow_frame.setStyleSheet("""

        background-color: rgb(205, 216, 224);
        background-repeat: no-repeat;
        background-position: center;
""")
        self.verticalLayout_2 = QVBoxLayout(self.drop_shadow_frame)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.top_bar = QFrame(self.drop_shadow_frame)
        self.top_bar.setObjectName(u"top_bar")
        self.top_bar.setMinimumSize(QSize(1280, 30))
        self.top_bar.setMaximumSize(QSize(16777215, 35))
        self.top_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.top_bar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.top_bar)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(10, 0, 0, 0)
        self.date_frame = QFrame(self.top_bar)
        self.date_frame.setObjectName(u"date_frame")
        self.date_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.date_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.date_frame)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.date_label = QLabel(self.date_frame)
        self.date_label.setObjectName(u"date_label")
        font = QFont(self.font_families[3],13) #Mondapick
        # font.setFamilies([u"Mondapick"])
        # font.setPointSize(13)
        self.date_label.setFont(font)
        self.date_label.setStyleSheet(u"color: rgb(0, 87, 151);\n"
"")

        self.horizontalLayout_3.addWidget(self.date_label)


        self.horizontalLayout_2.addWidget(self.date_frame)

        self.smart_title = QLabel(self.top_bar)
        self.smart_title.setObjectName(u"smart_title")
        
        # font1 = QFont()
        font1 = QFont(self.font_families[3],13) #Mondapick
        # font1.setFamilies([u"Mondapick"])
        # font1.setPointSize(13)
        # font1.setBold(False)
        # font1.setItalic(False)
        # font1.setStrikeOut(False)
        font1.setKerning(True)
        self.smart_title.setFont(font1)
        self.smart_title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.smart_title.setStyleSheet(u"color: rgb(0, 87, 151);")
        self.smart_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.smart_title)

        self.btns_frame = QFrame(self.top_bar)
        self.btns_frame.setObjectName(u"btns_frame")
        self.btns_frame.setMinimumSize(QSize(110, 25))
        self.btns_frame.setMaximumSize(QSize(130, 30))
        self.btns_frame.setStyleSheet(u"")
        self.btns_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.btns_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.btns_frame)
        self.horizontalLayout_4.setSpacing(10)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.btn_minimize = QPushButton(self.btns_frame)
        self.btn_minimize.setObjectName(u"btn_minimize")
        self.btn_minimize.setMinimumSize(QSize(17, 17))
        self.btn_minimize.setMaximumSize(QSize(18, 18))
        self.btn_minimize.setStyleSheet(u"QPushButton{\n"
"	background-color: rgb(255, 189, 68);\n"
"	border-radius:8px;\n"
"	border:none;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(254, 189, 68, 150);\n"
"}\n"
"\n"
"QToolTip{\n"
"	background-color: rgb(254, 189, 68);\n"
"	color: rgb(255, 255, 255);\n"
"	border:none;\n"
"	border-radius:2px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.btn_minimize)

        self.btn_maximize = QPushButton(self.btns_frame)
        self.btn_maximize.setObjectName(u"btn_maximize")
        self.btn_maximize.setMinimumSize(QSize(17, 17))
        self.btn_maximize.setMaximumSize(QSize(18, 18))
        self.btn_maximize.setStyleSheet(u"QPushButton{\n"
"	background-color: rgb(0, 202, 78);\n"
"	border-radius:8px;\n"
"	border:none;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(0, 202, 78, 150);\n"
"}\n"
"\n"
"QToolTip{\n"
"	background-color: rgb(0, 202, 78);\n"
"	color: rgb(255, 255, 255);\n"
"	border:none;\n"
"	border-radius:2px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.btn_maximize)

        self.btn_close = QPushButton(self.btns_frame)
        self.btn_close.setObjectName(u"btn_close")
        self.btn_close.setMinimumSize(QSize(17, 17))
        self.btn_close.setMaximumSize(QSize(18, 18))
        self.btn_close.setStyleSheet(u"QPushButton{\n"
"	background-color: rgb(255, 96, 92);\n"
"\n"
"	border-radius:8px;\n"
"	border:none;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(255, 96, 92, 150)\n"
"}\n"
"\n"
"QToolTip{\n"
"	background-color: rgb(255, 96, 92);\n"
"	color: rgb(255, 255, 255);\n"
"	border:none;\n"
"	border-radius:2px;\n"
"}\n"
"")

        self.horizontalLayout_4.addWidget(self.btn_close)


        self.horizontalLayout_2.addWidget(self.btns_frame, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_2.addWidget(self.top_bar)

        self.title_bar = QFrame(self.drop_shadow_frame)
        self.title_bar.setObjectName(u"title_bar")
        self.title_bar.setMinimumSize(QSize(1280, 100))
        self.title_bar.setMaximumSize(QSize(16777215, 100))
        self.title_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.title_bar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.title_bar)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(40, 0, 40, 0)
        self.btn_info = QPushButton(self.title_bar)
        self.btn_info.setObjectName(u"btn_info")
        self.btn_info.setMinimumSize(QSize(85, 85))
        self.btn_info.setStyleSheet(u"QPushButton{\n"
"	border:none;\n"
"	border-radius:12px;\n"
"	background-color: rgb(0, 87, 151);\n"
"	background-image: url(':/images/button_1.png');\n"
"    background-repeat: no-repeat;\n"
"    background-position: center;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(0, 87, 151, 150);\n"
"	background-image: url(':/images/button_1_hover.png');\n"
"}\n"
"")

        self.horizontalLayout_5.addWidget(self.btn_info, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.titile_label = QLabel(self.title_bar)
        self.titile_label.setObjectName(u"titile_label")
        font2 = QFont(self.font_families[0],42) #Arial
        # font2.setFamilies([u"Arial"])
        # font2.setPointSize(42)
        font2.setBold(True)
        self.titile_label.setFont(font2)
        self.titile_label.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"    max-height: 85px;  /* Tinggi maksimum background */\n"
"   max-width: 2000px;\n"
"min-width: 900px;\n"
"}\n"
"")

        self.horizontalLayout_5.addWidget(self.titile_label, 0, Qt.AlignmentFlag.AlignHCenter)

        self.framedoang = QFrame(self.title_bar)
        self.framedoang.setObjectName(u"framedoang")
        self.framedoang.setMinimumSize(QSize(85, 85))
        self.framedoang.setFrameShape(QFrame.Shape.StyledPanel)
        self.framedoang.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.framedoang, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_2.addWidget(self.title_bar)

        self.content_bar = QFrame(self.drop_shadow_frame)
        self.content_bar.setObjectName(u"content_bar")
        self.content_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.content_bar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.content_bar)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.frame_infomation = QFrame(self.content_bar)
        self.frame_infomation.setObjectName(u"frame_infomation")
        self.frame_infomation.setStyleSheet(u"")
        self.frame_infomation.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_infomation.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_infomation)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 20, 0, 0)
        self.frame_generalInfo = QFrame(self.frame_infomation)
        self.frame_generalInfo.setObjectName(u"frame_generalInfo")
        self.frame_generalInfo.setMinimumSize(QSize(596, 509))
        self.frame_generalInfo.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_generalInfo.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_generalInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_generalInfo)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_information = QLabel(self.frame_generalInfo)
        self.label_information.setObjectName(u"label_information")
        self.label_information.setMinimumSize(QSize(596, 52))
        self.label_information.setMaximumSize(QSize(916, 52))
        font3 = QFont(self.font_families[0],24) #Arial
        # font3.setFamilies([u"Arial"])
        # font3.setPointSize(24)
        font3.setBold(True)
        self.label_information.setFont(font3)
        self.label_information.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.label_information.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_information)

        self.frame_5 = QFrame(self.frame_generalInfo)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(596, 462))
        self.frame_5.setMaximumSize(QSize(596, 817))
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_5)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_information_2 = QLabel(self.frame_5)
        self.label_information_2.setObjectName(u"label_information_2")
        self.label_information_2.setMinimumSize(QSize(578, 444))
        self.label_information_2.setMaximumSize(QSize(578, 799))

        self.verticalLayout_5.addWidget(self.label_information_2)


        self.verticalLayout_4.addWidget(self.frame_5)


        self.verticalLayout_3.addWidget(self.frame_generalInfo)

        self.frame_btngeneralInfo = QFrame(self.frame_infomation)
        self.frame_btngeneralInfo.setObjectName(u"frame_btngeneralInfo")
        self.frame_btngeneralInfo.setMinimumSize(QSize(0, 45))
        self.frame_btngeneralInfo.setMaximumSize(QSize(16777215, 50))
        self.frame_btngeneralInfo.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_btngeneralInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_btngeneralInfo)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.choose_information = QComboBox(self.frame_btngeneralInfo)
        self.choose_information.setObjectName(u"choose_information")
        self.choose_information.setMinimumSize(QSize(0, 35))
        self.choose_information.setMaximumSize(QSize(16777215, 35))
        font4 = QFont(self.font_families[2],12) #AlteHaas
        # font4.setFamilies([u"Alte Haas Grotesk"])
        # font4.setPointSize(12)
        font4.setBold(True)
        self.choose_information.setFont(font4)
        self.choose_information.setStyleSheet(u"QComboBox {\n"
"    background-color: rgb(54, 206, 147); /* Warna latar belakang combo box */\n"
"    color: rgb(255, 255, 255); /* Warna teks */\n"
"    border: 2px solid rgb(30, 180, 120); /* Border yang lebih gelap dari warna latar belakang */\n"
"    border-radius: 8px; /* Sudut dibulatkan */\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    border-left: 2px solid rgb(30, 180, 120); /* Border lebih gelap pada sisi kiri dropdown */\n"
"    width: 20px; /* Lebar area drop-down */\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(down_arrow_icon.png); /* Mengatur ikon panah bawah */\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: rgb(54, 206, 147); /* Warna latar belakang item list */\n"
"    selection-background-color: rgba(30, 180, 120, 150); /* Warna latar belakang item yang dipilih dengan transparansi */\n"
"    color: rgb(255, 255, 255); /* Warna teks item */\n"
"    border-radius: 8px; /* Sudut dibulatkan untuk i"
                        "tem list */\n"
"}\n"
"")
        self.choose_information.setEditable(False)

        self.horizontalLayout_6.addWidget(self.choose_information)


        self.verticalLayout_3.addWidget(self.frame_btngeneralInfo)


        self.horizontalLayout.addWidget(self.frame_infomation)

        self.horizontalSpacer_3 = QSpacerItem(30, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.frame_const = QFrame(self.content_bar)
        self.frame_const.setObjectName(u"frame_const")
        self.frame_const.setMinimumSize(QSize(498, 0))
        self.frame_const.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_const.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_const)
        self.verticalLayout_6.setSpacing(15)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 20, 0, 0)
        self.frame_status = QFrame(self.frame_const)
        self.frame_status.setObjectName(u"frame_status")
        self.frame_status.setMinimumSize(QSize(556, 240))
        self.frame_status.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_status.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_status.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame_status)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.label_judul_con = QLabel(self.frame_status)
        self.label_judul_con.setObjectName(u"label_judul_con")
        self.label_judul_con.setMinimumSize(QSize(556, 52))
        self.label_judul_con.setMaximumSize(QSize(1206, 52))
        self.label_judul_con.setFont(font3)
        self.label_judul_con.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.label_judul_con.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.label_judul_con)

        self.frame_isi_status = QFrame(self.frame_status)
        self.frame_isi_status.setObjectName(u"frame_isi_status")
        self.frame_isi_status.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_isi_status.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_isi_status)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_connection = QLabel(self.frame_isi_status)
        self.label_connection.setObjectName(u"label_connection")

        self.verticalLayout_8.addWidget(self.label_connection)


        self.verticalLayout_7.addWidget(self.frame_isi_status)


        self.verticalLayout_6.addWidget(self.frame_status)

        self.frame_simcon = QFrame(self.frame_const)
        self.frame_simcon.setObjectName(u"frame_simcon")
        self.frame_simcon.setMinimumSize(QSize(556, 240))
        self.frame_simcon.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_simcon.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_simcon.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_simcon)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.label_judul_con_2 = QLabel(self.frame_simcon)
        self.label_judul_con_2.setObjectName(u"label_judul_con_2")
        self.label_judul_con_2.setMinimumSize(QSize(556, 52))
        self.label_judul_con_2.setMaximumSize(QSize(1206, 52))
        self.label_judul_con_2.setFont(font3)
        self.label_judul_con_2.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.label_judul_con_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.label_judul_con_2)

        self.frame_isi_conf = QFrame(self.frame_simcon)
        self.frame_isi_conf.setObjectName(u"frame_isi_conf")
        self.frame_isi_conf.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_isi_conf.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame_isi_conf)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.frame = QFrame(self.frame_isi_conf)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_ket1 = QLabel(self.frame)
        self.label_ket1.setObjectName(u"label_ket1")
        font5 = QFont(self.font_families[4],16) #Franklin
        # font5.setFamilies([u"Franklin Gothic Medium Cond"])
        # font5.setPointSize(16)
        self.label_ket1.setFont(font5)
        self.label_ket1.setStyleSheet(u"Color: rgb(0, 87, 151);")

        self.horizontalLayout_8.addWidget(self.label_ket1)

        self.inputNomor = QLineEdit(self.frame)
        self.inputNomor.setObjectName(u"inputNomor")
        font6 = QFont(self.font_families[4],12) #Franklin
        # font6.setFamilies([u"Franklin Gothic Medium Cond"])
        # font6.setPointSize(12)
        self.inputNomor.setFont(font6)
        self.inputNomor.setStyleSheet(u"QLineEdit {\n"
"    background-color: rgba(255, 255, 255, 0.8); /* Warna latar belakang putih dengan sedikit transparansi */\n"
"    color: rgb(0, 87, 151); /* Warna teks */\n"
"    border: 2px solid rgb(0, 87, 151); /* Garis batas dengan warna yang sama */\n"
"    border-radius: 8px; /* Membuat sudut lebih bulat */\n"
"    padding: 5px; /* Memberi jarak antara teks dan batas */\n"
"}\n"
"\n"
"/* Saat fokus */\n"
"QLineEdit:focus {\n"
"    border: 2px solid rgb(0, 122, 200); /* Warna batas saat fokus (lebih terang) */\n"
"    background-color: rgba(0, 87, 151, 0.1); /* Latar belakang yang lebih gelap saat fokus */\n"
"}\n"
"")

        self.horizontalLayout_8.addWidget(self.inputNomor)


        self.verticalLayout_10.addWidget(self.frame)

        self.frame_2 = QFrame(self.frame_isi_conf)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_ket2 = QLabel(self.frame_2)
        self.label_ket2.setObjectName(u"label_ket2")
        self.label_ket2.setFont(font5)
        self.label_ket2.setStyleSheet(u"Color: rgb(0, 87, 151);")

        self.horizontalLayout_9.addWidget(self.label_ket2)

        self.inputLokasi = QLineEdit(self.frame_2)
        self.inputLokasi.setObjectName(u"inputLokasi")
        self.inputLokasi.setFont(font6)
        self.inputLokasi.setStyleSheet(u"QLineEdit {\n"
"    background-color: rgba(255, 255, 255, 0.8); /* Warna latar belakang putih dengan sedikit transparansi */\n"
"    color: rgb(0, 87, 151); /* Warna teks */\n"
"    border: 2px solid rgb(0, 87, 151); /* Garis batas dengan warna yang sama */\n"
"    border-radius: 8px; /* Membuat sudut lebih bulat */\n"
"    padding: 5px; /* Memberi jarak antara teks dan batas */\n"
"}\n"
"\n"
"/* Saat fokus */\n"
"QLineEdit:focus {\n"
"    border: 2px solid rgb(0, 122, 200); /* Warna batas saat fokus (lebih terang) */\n"
"    background-color: rgba(0, 87, 151, 0.1); /* Latar belakang yang lebih gelap saat fokus */\n"
"}\n"
"")

        self.horizontalLayout_9.addWidget(self.inputLokasi)


        self.verticalLayout_10.addWidget(self.frame_2)

        self.frame_3 = QFrame(self.frame_isi_conf)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_10.setSpacing(6)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_ket2_2 = QLabel(self.frame_3)
        self.label_ket2_2.setObjectName(u"label_ket2_2")
        self.label_ket2_2.setMinimumSize(QSize(186, 0))
        self.label_ket2_2.setMaximumSize(QSize(55, 16777215))
        self.label_ket2_2.setFont(font5)
        self.label_ket2_2.setStyleSheet(u"Color: rgb(0, 87, 151);")

        self.horizontalLayout_10.addWidget(self.label_ket2_2)

        self.lokasinomor = QComboBox(self.frame_3)
        self.lokasinomor.setObjectName(u"lokasinomor")
        self.lokasinomor.setMinimumSize(QSize(279, 0))
        self.lokasinomor.setMaximumSize(QSize(16777212, 16777215))
        font7 = QFont(self.font_families[2],10) #AlteHaas
        # font7.setFamilies([u"Alte Haas Grotesk"])
        # font7.setPointSize(10)
        font7.setBold(True)
        self.lokasinomor.setFont(font7)
        self.lokasinomor.setStyleSheet(u"QComboBox {\n"
"    background-color: rgb(220, 75, 75); /* Warna latar belakang combo box dengan merah lembut */\n"
"    color: rgb(255, 255, 255); /* Warna teks tetap putih */\n"
"    border: 2px solid rgb(180, 50, 50); /* Border yang lebih gelap dari warna latar belakang */\n"
"    border-radius: 8px; /* Sudut dibulatkan */\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    border-left: 2px solid rgb(180, 50, 50); /* Border lebih gelap pada sisi kiri dropdown */\n"
"    width: 20px; /* Lebar area drop-down */\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(down_arrow_icon.png); /* Mengatur ikon panah bawah */\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: rgb(220, 75, 75); /* Warna latar belakang item list merah lembut */\n"
"    selection-background-color: rgba(180, 50, 50, 150); /* Warna latar belakang item yang dipilih dengan transparansi */\n"
"    color: rgb(255, 255, 255); /* Warna teks item tetap putih */\n"
""
                        "    border-radius: 8px; /* Sudut dibulatkan untuk item list */\n"
"}\n"
"")

        self.horizontalLayout_10.addWidget(self.lokasinomor)

        self.btn_hapuslokasinomor = QPushButton(self.frame_3)
        self.btn_hapuslokasinomor.setObjectName(u"btn_hapuslokasinomor")
        self.btn_hapuslokasinomor.setMinimumSize(QSize(56, 35))
        self.btn_hapuslokasinomor.setMaximumSize(QSize(100, 16777215))
        font8 = QFont(self.font_families[0],10) #Arial
        # font8.setFamilies([u"Arial"])
        # font8.setPointSize(10)
        font8.setBold(True)
        self.btn_hapuslokasinomor.setFont(font8)
        self.btn_hapuslokasinomor.setStyleSheet(u"QPushButton{\n"
"	border:none;\n"
"	border-radius:12px;\n"
"	background-color:rgb(220, 50, 50); \n"
"		\n"
"	color: rgb(255, 255, 255);\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(220, 50, 50, 150);\n"
"}\n"
"")

        self.horizontalLayout_10.addWidget(self.btn_hapuslokasinomor)


        self.verticalLayout_10.addWidget(self.frame_3)


        self.verticalLayout_9.addWidget(self.frame_isi_conf)


        self.verticalLayout_6.addWidget(self.frame_simcon)

        self.frame_helber = QFrame(self.frame_const)
        self.frame_helber.setObjectName(u"frame_helber")
        self.frame_helber.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_helber.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_helber)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.contact = QPushButton(self.frame_helber)
        self.contact.setObjectName(u"contact")
        self.contact.setMinimumSize(QSize(185, 35))
        self.contact.setMaximumSize(QSize(185, 35))
        font9 = QFont(self.font_families[0],11) #Arial
        # font9.setFamilies([u"Arial"])
        # font9.setPointSize(12)
        font9.setBold(True)
        self.contact.setFont(font9)
        self.contact.setStyleSheet(u"QPushButton{\n"
"	border:none;\n"
"	border-radius:12px;\n"
"	background-color: rgb(0, 87, 151);\n"
"		\n"
"	color: rgb(255, 255, 255);\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgba(0, 87, 151, 150);\n"
"}\n"
"")

        self.horizontalLayout_7.addWidget(self.contact)


        self.verticalLayout_6.addWidget(self.frame_helber)


        self.horizontalLayout.addWidget(self.frame_const)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)


        self.verticalLayout_2.addWidget(self.content_bar)


        self.verticalLayout.addWidget(self.drop_shadow_frame)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.date_label.setText(QCoreApplication.translate("Form", u"18:07 - Senin, 26 Agustus 2024", None))
        self.smart_title.setText(QCoreApplication.translate("Form", u"Smart Tank - Vokta DR", None))
#if QT_CONFIG(tooltip)
        self.btn_minimize.setToolTip(QCoreApplication.translate("Form", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.btn_minimize.setText("")
#if QT_CONFIG(tooltip)
        self.btn_maximize.setToolTip(QCoreApplication.translate("Form", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.btn_maximize.setText("")
#if QT_CONFIG(tooltip)
        self.btn_close.setToolTip(QCoreApplication.translate("Form", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.btn_close.setText("")
        self.btn_info.setText("")
        self.titile_label.setText(QCoreApplication.translate("Form", u"SISTEM MONITORING TANDON AIR", None))
        self.label_information.setText(QCoreApplication.translate("Form", u"Informasi", None))
        self.label_information_2.setText("")
        self.choose_information.setCurrentText("")
        self.choose_information.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Informasi", None))
        self.label_judul_con.setText(QCoreApplication.translate("Form", u"Connection Status", None))
        self.label_connection.setText("")
        self.label_judul_con_2.setText(QCoreApplication.translate("Form", u"SIM & Location Configuration", None))
        self.label_ket1.setText(QCoreApplication.translate("Form", u"Input Nomor Tandon Air", None))
        self.inputNomor.setText("")
        self.label_ket2.setText(QCoreApplication.translate("Form", u"Input Lokasi Tandon Air ", None))
        self.inputLokasi.setText("")
        self.label_ket2_2.setText(QCoreApplication.translate("Form", u"Hapus Lokasi & Nomor", None))
        self.btn_hapuslokasinomor.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.contact.setText(QCoreApplication.translate("Form", u"Helber - Contact Us", None))
        
        self.choose_information.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Informasi", None))
        self.choose_information.addItems(["Infomasi Alat", "Informasi Sensor", "History Data", "Grafik History Data"])
        
        self.inputNomor.setPlaceholderText(QCoreApplication.translate("Form", u"898123...", None))
        self.lokasinomor.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Lokasi & Nomor", None))
        self.inputLokasi.setPlaceholderText(QCoreApplication.translate("Form", u"Sleman", None))
    # retranslateUi
        

    def load_custom_fonts(self, font_paths):
        font_families = []
        for path in font_paths:
                font_id = QFontDatabase.addApplicationFont(path)
                families = QFontDatabase.applicationFontFamilies(font_id)
                if families:
                        font_families.append(families[0])  # Ambil nama keluarga font pertama
                else:
                        print(f"Font tidak ditemukan atau gagal dimuat: {path}")
                        # Font tidak ikut di repo (lisensi), pakai font sistem sebagai cadangan.
                        nama = os.path.splitext(os.path.basename(path.replace("\\", "/")))[0]
                        font_families.append(nama.title())
        return font_families

    def resource_path(self, relative_path):
        """ Get absolute path to resource, works for dev and for PyInstaller """
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")

        return os.path.join(base_path, relative_path)
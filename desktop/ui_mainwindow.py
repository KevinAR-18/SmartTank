# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindowlYPAkq.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QMainWindow, QProgressBar,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)
import images_rc
import os,sys

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
            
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
        
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 720)
        MainWindow.setMinimumSize(QSize(1280, 720))
        MainWindow.setMaximumSize(QSize(1920, 1080))
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setMinimumSize(QSize(1280, 720))
        self.centralwidget.setMaximumSize(QSize(1920, 1080))
#         self.centralwidget.setStyleSheet(u"#drop_shadow_frame {\n"
# "    background-color: rgb(205, 216, 224);\n"
# "    background-image: url(:/images/Background.jpg); \n"
# "    background-repeat: no-repeat;\n"
# "    background-position: center;\n"
# "	background-size: cover; /* Buat gambar memenuhi seluruh frame */\n"
# "\n"
# "}\n"
# "")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.drop_shadow_frame = QFrame(self.centralwidget)
        self.drop_shadow_frame.setObjectName(u"drop_shadow_frame")
        self.drop_shadow_frame.setStyleSheet(u"")
        self.drop_shadow_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.drop_shadow_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.drop_shadow_frame.setStyleSheet("""
        background-color: rgb(205, 216, 224);
        background-repeat: no-repeat;
        background-position: center;
""")
        self.verticalLayout = QVBoxLayout(self.drop_shadow_frame)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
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


        self.verticalLayout.addWidget(self.top_bar)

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


        self.verticalLayout.addWidget(self.title_bar)

        self.content_bar = QFrame(self.drop_shadow_frame)
        self.content_bar.setObjectName(u"content_bar")
        self.content_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.content_bar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.content_bar)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 15, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer)

        self.frame_sensor = QFrame(self.content_bar)
        self.frame_sensor.setObjectName(u"frame_sensor")
        self.frame_sensor.setMinimumSize(QSize(686, 0))
        self.frame_sensor.setMaximumSize(QSize(1326, 16777215))
        self.frame_sensor.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_sensor.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_sensor)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 20, 0, 0)
        self.frame_info = QFrame(self.frame_sensor)
        self.frame_info.setObjectName(u"frame_info")
        self.frame_info.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_info.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout = QGridLayout(self.frame_info)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setHorizontalSpacing(10)
        self.gridLayout.setVerticalSpacing(15)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_suhu = QFrame(self.frame_info)
        self.frame_suhu.setObjectName(u"frame_suhu")
        self.frame_suhu.setMinimumSize(QSize(336, 248))
        self.frame_suhu.setMaximumSize(QSize(504, 372))
        self.frame_suhu.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_suhu.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_suhu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_suhu)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.title_suhu = QLabel(self.frame_suhu)
        self.title_suhu.setObjectName(u"title_suhu")
        self.title_suhu.setMinimumSize(QSize(336, 52))
        self.title_suhu.setMaximumSize(QSize(504, 78))
        font3 = QFont(self.font_families[0],24) #Arial
        # font3.setFamilies([u"Arial"])
        # font3.setPointSize(24)
        font3.setBold(True)
        self.title_suhu.setFont(font3)
        self.title_suhu.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.title_suhu.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.title_suhu)

        self.suhu_value_label = QLabel(self.frame_suhu)
        self.suhu_value_label.setObjectName(u"suhu_value_label")
        self.suhu_value_label.setMinimumSize(QSize(336, 145))
        self.suhu_value_label.setMaximumSize(QSize(504, 217))
        font4 = QFont(self.font_families[1],55) #Gobold
        # font4.setFamilies([u"Gobold Uplow"])
        # font4.setPointSize(55)
        font4.setBold(False)
        self.suhu_value_label.setFont(font4)
        self.suhu_value_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}\n"
"")
        self.suhu_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.suhu_value_label)

        self.frame_ketsuhu = QFrame(self.frame_suhu)
        self.frame_ketsuhu.setObjectName(u"frame_ketsuhu")
        self.frame_ketsuhu.setMinimumSize(QSize(336, 51))
        self.frame_ketsuhu.setMaximumSize(QSize(504, 76))
        self.frame_ketsuhu.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_ketsuhu.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_ketsuhu)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.celsius_label = QLabel(self.frame_ketsuhu)
        self.celsius_label.setObjectName(u"celsius_label")
        self.celsius_label.setMaximumSize(QSize(100, 35))
        font5 = QFont(self.font_families[0],16) #Arial
        # font5.setFamilies([u"Arial"])
        # font5.setPointSize(16)
        font5.setBold(True)
        self.celsius_label.setFont(font5)
        self.celsius_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}")
        self.celsius_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.celsius_label)

        self.suhu_status_label = QLabel(self.frame_ketsuhu)
        self.suhu_status_label.setObjectName(u"suhu_status_label")
        self.suhu_status_label.setMaximumSize(QSize(100, 35))
        self.suhu_status_label.setFont(font5)
        self.suhu_status_label.setStyleSheet(u"QLabel {\n"
"	background-color: rgb(43, 183, 216); /* Warna latar belakang solid */\n"
"    color: white;  /* Warna teks */\n"
"    padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 8px;  /* Membuat sudut bulat */\n"
"}\n"
"")
        self.suhu_status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.suhu_status_label)


        self.verticalLayout_4.addWidget(self.frame_ketsuhu)


        self.gridLayout.addWidget(self.frame_suhu, 0, 0, 1, 1)

        self.frame_tds = QFrame(self.frame_info)
        self.frame_tds.setObjectName(u"frame_tds")
        self.frame_tds.setMinimumSize(QSize(336, 248))
        self.frame_tds.setMaximumSize(QSize(504, 372))
        self.frame_tds.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_tds.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_tds.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_tds)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.title_tds = QLabel(self.frame_tds)
        self.title_tds.setObjectName(u"title_tds")
        self.title_tds.setMinimumSize(QSize(336, 52))
        self.title_tds.setMaximumSize(QSize(504, 78))
        self.title_tds.setFont(font3)
        self.title_tds.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.title_tds.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.title_tds)

        self.tds_value_label = QLabel(self.frame_tds)
        self.tds_value_label.setObjectName(u"tds_value_label")
        self.tds_value_label.setMinimumSize(QSize(336, 145))
        self.tds_value_label.setMaximumSize(QSize(504, 217))
        self.tds_value_label.setFont(font4)
        self.tds_value_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}\n"
"")
        self.tds_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.tds_value_label)

        self.frame_kettds = QFrame(self.frame_tds)
        self.frame_kettds.setObjectName(u"frame_kettds")
        self.frame_kettds.setMinimumSize(QSize(336, 51))
        self.frame_kettds.setMaximumSize(QSize(504, 76))
        self.frame_kettds.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_kettds.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_kettds)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.tds_label = QLabel(self.frame_kettds)
        self.tds_label.setObjectName(u"tds_label")
        self.tds_label.setMaximumSize(QSize(100, 35))
        self.tds_label.setFont(font5)
        self.tds_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}")
        self.tds_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.tds_label)

        self.tds_status_label = QLabel(self.frame_kettds)
        self.tds_status_label.setObjectName(u"tds_status_label")
        self.tds_status_label.setMaximumSize(QSize(100, 35))
        self.tds_status_label.setFont(font5)
        self.tds_status_label.setStyleSheet(u"QLabel {\n"
"	background-color: rgb(43, 183, 216); /* Warna latar belakang solid */\n"
"    color: white;  /* Warna teks */\n"
"    padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 8px;  /* Membuat sudut bulat */\n"
"}\n"
"")
        self.tds_status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.tds_status_label)


        self.verticalLayout_5.addWidget(self.frame_kettds)


        self.gridLayout.addWidget(self.frame_tds, 0, 1, 1, 1)

        self.frame_ph = QFrame(self.frame_info)
        self.frame_ph.setObjectName(u"frame_ph")
        self.frame_ph.setMinimumSize(QSize(336, 248))
        self.frame_ph.setMaximumSize(QSize(504, 372))
        self.frame_ph.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_ph.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_ph.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_ph)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.title_ph = QLabel(self.frame_ph)
        self.title_ph.setObjectName(u"title_ph")
        self.title_ph.setMinimumSize(QSize(336, 52))
        self.title_ph.setMaximumSize(QSize(504, 78))
        self.title_ph.setFont(font3)
        self.title_ph.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.title_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.title_ph)

        self.ph_value_label = QLabel(self.frame_ph)
        self.ph_value_label.setObjectName(u"ph_value_label")
        self.ph_value_label.setMinimumSize(QSize(336, 145))
        self.ph_value_label.setMaximumSize(QSize(504, 217))
        self.ph_value_label.setFont(font4)
        self.ph_value_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}\n"
"")
        self.ph_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.ph_value_label)

        self.frame_ketph = QFrame(self.frame_ph)
        self.frame_ketph.setObjectName(u"frame_ketph")
        self.frame_ketph.setMinimumSize(QSize(336, 51))
        self.frame_ketph.setMaximumSize(QSize(504, 76))
        self.frame_ketph.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_ketph.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_ketph)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.ph_status_label = QLabel(self.frame_ketph)
        self.ph_status_label.setObjectName(u"ph_status_label")
        self.ph_status_label.setMaximumSize(QSize(100, 35))
        self.ph_status_label.setFont(font5)
        self.ph_status_label.setStyleSheet(u"QLabel {\n"
"	background-color: rgb(43, 183, 216); /* Warna latar belakang solid */\n"
"    color: white;  /* Warna teks */\n"
"    padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 8px;  /* Membuat sudut bulat */\n"
"}\n"
"")
        self.ph_status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_9.addWidget(self.ph_status_label)


        self.verticalLayout_6.addWidget(self.frame_ketph)


        self.gridLayout.addWidget(self.frame_ph, 1, 0, 1, 1)

        self.frame_water = QFrame(self.frame_info)
        self.frame_water.setObjectName(u"frame_water")
        self.frame_water.setMinimumSize(QSize(336, 248))
        self.frame_water.setMaximumSize(QSize(504, 372))
        self.frame_water.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_water.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_water.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame_water)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.title_water = QLabel(self.frame_water)
        self.title_water.setObjectName(u"title_water")
        self.title_water.setMinimumSize(QSize(336, 52))
        self.title_water.setMaximumSize(QSize(504, 78))
        self.title_water.setFont(font3)
        self.title_water.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.title_water.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.title_water)

        self.water_label = QLabel(self.frame_water)
        self.water_label.setObjectName(u"water_label")
        self.water_label.setMinimumSize(QSize(336, 145))
        self.water_label.setMaximumSize(QSize(504, 217))
        self.water_label.setFont(font4)
        self.water_label.setStyleSheet(u"QLabel {\n"
" color: rgb(0, 87, 151);  \n"
"}\n"
"")
        self.water_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.water_label)

        self.frame_ketwater = QFrame(self.frame_water)
        self.frame_ketwater.setObjectName(u"frame_ketwater")
        self.frame_ketwater.setMinimumSize(QSize(336, 51))
        self.frame_ketwater.setMaximumSize(QSize(504, 76))
        self.frame_ketwater.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_ketwater.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_ketwater)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.water_bar_label = QProgressBar(self.frame_ketwater)
        self.water_bar_label.setObjectName(u"water_bar_label")
        self.water_bar_label.setMaximumSize(QSize(200, 35))
        font6 = QFont(self.font_families[1],11) #Gobold
        # font6.setFamilies([u"Gobold Uplow"])
        # font6.setPointSize(11)
        self.water_bar_label.setFont(font6)
        self.water_bar_label.setStyleSheet(u"QProgressBar {\n"
"    border: 2px solid #005797; /* Border luar dengan warna tema */\n"
"    border-radius: 8px; /* Sudut dibulatkan */\n"
"    background-color: #e0e0e0; /* Warna latar belakang progress bar */\n"
"    text-align: center; /* Teks berada di tengah progress bar */\n"
"    padding: 2px;\n"
"}\n"
"\n"
"QProgressBar::chunk {\n"
"    background-color: #005797; /* Warna bagian yang terisi */\n"
"    border-radius: 8px; /* Sudut dibulatkan pada bagian yang terisi */\n"
"}")
        self.water_bar_label.setMinimum(0)
        self.water_bar_label.setValue(70)

        self.horizontalLayout_10.addWidget(self.water_bar_label)


        self.verticalLayout_7.addWidget(self.frame_ketwater)


        self.gridLayout.addWidget(self.frame_water, 1, 1, 1, 1)


        self.verticalLayout_2.addWidget(self.frame_info)

        self.frame_btninfo = QFrame(self.frame_sensor)
        self.frame_btninfo.setObjectName(u"frame_btninfo")
        self.frame_btninfo.setMinimumSize(QSize(0, 45))
        self.frame_btninfo.setMaximumSize(QSize(16777215, 50))
        self.frame_btninfo.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_btninfo.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.frame_btninfo)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.btn_update_data = QPushButton(self.frame_btninfo)
        self.btn_update_data.setObjectName(u"btn_update_data")
        self.btn_update_data.setMinimumSize(QSize(0, 35))
        self.btn_update_data.setMaximumSize(QSize(130, 35))
        font7 = QFont(self.font_families[2],12) #AlteHaas
        # font7.setFamilies([u"Alte Haas Grotesk"])
        # font7.setPointSize(12)
        font7.setBold(True)
        self.btn_update_data.setFont(font7)
        self.btn_update_data.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(54, 194, 206); /* Warna latar belakang tombol */\n"
"    color: rgb(255, 255, 255); /* Warna teks tombol */\n"
"    border: 2px solid rgb(30, 150, 160); /* Border yang lebih gelap dari warna latar belakang */\n"
"    border-radius: 8px; /* Radius sudut tombol */\n"
"    padding: 5px; /* Padding di dalam tombol */\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(54, 194, 206, 150); /* Warna latar belakang saat hover dengan transparansi */\n"
"    border: 2px solid rgba(20, 120, 130,150); /* Border yang lebih gelap saat hover */\n"
"}\n"
"\n"
"QToolTip{\n"
"	background-color: rgb(54, 194, 206);\n"
"	color: rgb(255, 255, 255);\n"
"	border:none;\n"
"	border-radius:2px;\n"
"}\n"
"")

        self.horizontalLayout_11.addWidget(self.btn_update_data)


        self.verticalLayout_2.addWidget(self.frame_btninfo)


        self.horizontalLayout_6.addWidget(self.frame_sensor)

        self.horizontalSpacer_3 = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_3)

        self.frame_gps = QFrame(self.content_bar)
        self.frame_gps.setObjectName(u"frame_gps")
        self.frame_gps.setMinimumSize(QSize(500, 571))
        self.frame_gps.setMaximumSize(QSize(750, 16777215))
        self.frame_gps.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_gps.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_gps)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 20, 0, 0)
        self.frame_widgetgps = QFrame(self.frame_gps)
        self.frame_widgetgps.setObjectName(u"frame_widgetgps")
        self.frame_widgetgps.setMinimumSize(QSize(498, 509))
        self.frame_widgetgps.setMaximumSize(QSize(747, 764))
        self.frame_widgetgps.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius:12px;")
        self.frame_widgetgps.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_widgetgps.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_widgetgps)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_lokasi = QLabel(self.frame_widgetgps)
        self.label_lokasi.setObjectName(u"label_lokasi")
        self.label_lokasi.setMinimumSize(QSize(336, 52))
        self.label_lokasi.setMaximumSize(QSize(504, 78))
        self.label_lokasi.setFont(font3)
        self.label_lokasi.setStyleSheet(u"QLabel {\n"
"    background-color: rgb(0, 87, 151);\n"
"    color: white;  /* Warna teks */\n"
"    padding: 2px;  /* Padding untuk memberi jarak antara teks dan border */\n"
"    border-radius: 10px;  /* Membuat sudut bulat */\n"
"\n"
"}\n"
"")
        self.label_lokasi.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_8.addWidget(self.label_lokasi)

        self.widget_gps = QWidget(self.frame_widgetgps)
        self.widget_gps.setObjectName(u"widget_gps")
        self.widget_gps.setMinimumSize(QSize(0, 452))

        self.verticalLayout_8.addWidget(self.widget_gps)


        self.verticalLayout_3.addWidget(self.frame_widgetgps)

        self.frame_btngps = QFrame(self.frame_gps)
        self.frame_btngps.setObjectName(u"frame_btngps")
        self.frame_btngps.setMinimumSize(QSize(0, 45))
        self.frame_btngps.setMaximumSize(QSize(16777215, 50))
        self.frame_btngps.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_btngps.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.frame_btngps)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.choose_lokasi = QComboBox(self.frame_btngps)
        self.choose_lokasi.setObjectName(u"choose_lokasi")
        self.choose_lokasi.setMinimumSize(QSize(0, 35))
        self.choose_lokasi.setMaximumSize(QSize(16777215, 35))
        self.choose_lokasi.setFont(font7)
        self.choose_lokasi.setStyleSheet(u"QComboBox {\n"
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
        self.choose_lokasi.setEditable(False)
        self.choose_lokasi.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Lokasi", None))
        

        self.horizontalLayout_12.addWidget(self.choose_lokasi)


        self.verticalLayout_3.addWidget(self.frame_btngps)


        self.horizontalLayout_6.addWidget(self.frame_gps)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addWidget(self.content_bar)


        self.horizontalLayout.addWidget(self.drop_shadow_frame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.date_label.setText(QCoreApplication.translate("MainWindow", u"18:07 - Senin, 26 Agustus 2024", None))
        self.smart_title.setText(QCoreApplication.translate("MainWindow", u"Smart Tank - Vokta DR", None))
#if QT_CONFIG(tooltip)
        self.btn_minimize.setToolTip(QCoreApplication.translate("MainWindow", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.btn_minimize.setText("")
#if QT_CONFIG(tooltip)
        self.btn_maximize.setToolTip(QCoreApplication.translate("MainWindow", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.btn_maximize.setText("")
#if QT_CONFIG(tooltip)
        self.btn_close.setToolTip(QCoreApplication.translate("MainWindow", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.btn_close.setText("")
        self.btn_info.setText("")
        self.titile_label.setText(QCoreApplication.translate("MainWindow", u"SISTEM MONITORING TANDON AIR", None))
        self.title_suhu.setText(QCoreApplication.translate("MainWindow", u"Suhu", None))
        self.suhu_value_label.setText(QCoreApplication.translate("MainWindow", u"16\u00b0", None))
        self.celsius_label.setText(QCoreApplication.translate("MainWindow", u"Celsius", None))
        self.suhu_status_label.setText(QCoreApplication.translate("MainWindow", u"Normal", None))
        self.title_tds.setText(QCoreApplication.translate("MainWindow", u"TDS", None))
        self.tds_value_label.setText(QCoreApplication.translate("MainWindow", u"50", None))
        self.tds_label.setText(QCoreApplication.translate("MainWindow", u"ppm", None))
        self.tds_status_label.setText(QCoreApplication.translate("MainWindow", u"Normal", None))
        self.title_ph.setText(QCoreApplication.translate("MainWindow", u"pH", None))
        self.ph_value_label.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.ph_status_label.setText(QCoreApplication.translate("MainWindow", u"Netral", None))
        self.title_water.setText(QCoreApplication.translate("MainWindow", u"Water Level", None))
        self.water_label.setText(QCoreApplication.translate("MainWindow", u"70%", None))
        self.water_bar_label.setFormat("")
#if QT_CONFIG(tooltip)
        self.btn_update_data.setToolTip(QCoreApplication.translate("MainWindow", u"Update Nilai Deteksi Sensor pada Air Tandon", None))
#endif // QT_CONFIG(tooltip)
        self.btn_update_data.setText(QCoreApplication.translate("MainWindow", u"Update Data", None))
        self.label_lokasi.setText(QCoreApplication.translate("MainWindow", u"Lokasi", None))
        self.choose_lokasi.setCurrentText("")
        self.choose_lokasi.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Pilih Lokasi", None))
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


# Import Library
import sys , time, serial, os, platform, webbrowser, csv, json
from datetime import datetime
from serial.tools import list_ports

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtGui import QPixmap
from PySide6.QtCore import (QCoreApplication, QPropertyAnimation, QDate, QDateTime, QMetaObject, QObject, QPoint, QRect, QSize, QTime, QTimer, QUrl, Qt, QEvent)
from PySide6.QtCore import QStandardPaths

from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor, QFont, QFontDatabase, QIcon, QKeySequence, QLinearGradient, QPalette, QPainter, QPixmap, QRadialGradient)
from PySide6.QtWidgets import *
from PySide6.QtWebEngineWidgets import QWebEngineView

import pyqtgraph as pg

from datetime import datetime, timedelta

from serial.tools import list_ports

# Mengimport GUI File
from ui_mainwindow import Ui_MainWindow
from ui_widget import Ui_Form

# Import Functions untuk MainWindow dan InfoWidget
from functions import *

# Class untuk mengatur Hari dan Waktu pada MainWindow dan InfoWidget
class Date():
    def update_time(self, label):
        # Ambil data waktu dan tanggal sekarang.
        current_time = QDateTime.currentDateTime()

        # Format waktu dan tanggal menjadi "HH:mm - dddd, dd MMMM yyyy"
        time_text = current_time.toString("HH:mm")
        date_text = current_time.toString("dddd, dd MMMM yyyy")

        # Menggabungkan waktu dan tanggal into one string
        full_text = f"{time_text} - {date_text}"

        # Mengupdate label pada MainWindow dan Widget dengan QCoreApplication.translate
        label.setText(QCoreApplication.translate("MainWindow", full_text, None))
        
# Class untuk menampilkan Grafik berdasarkan history data.
class GraphDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setStyleSheet("background-color: rgb(205, 216, 224);") # Mengatur Warna Background.
        self.setWindowTitle("Grafik History Data")  # Mengatur judul window.
        self.setMinimumSize(800, 600)  # Set ukuran minimum window (800x600) untuk melihat grafik.
        
        # Daftar path font relatif
        font_paths = [
            "font\\ARIAL.TTF",
            "font\\GOBOLD UPLOW.OTF", 
            "font\\ALTEHAASGROTESKREGULAR.TTF",
            "font\\MONDAPICK.TTF",
            "font\\FRAMDCN.TTF"
        ]
        
        # Konversi ke path absolut dan muat semua font
        absolute_font_paths = [self.resource_path(font) for font in font_paths]
        # Muat semua font
        self.font_families = self.load_custom_fonts(absolute_font_paths)
        
        # Layout untuk dialog
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        
        # Membuat label untuk judul grafik dan pengaturan label judul.
        self.graph_title_label = QLabel("Grafik History Data")
        font1 = QFont(self.font_families[0],16) #Arial
        font1.setBold(True)
        self.graph_title_label.setFont(font1)
        self.graph_title_label.setAlignment(Qt.AlignCenter)
        self.graph_title_label.setStyleSheet("""
            QLabel {
                background-color: rgb(0, 87, 151);
                color: white;
                border-radius: 10px;  /* Tambahkan titik koma */
                padding: 2px;  /* Pastikan ini di dalam {} */
            }
        """)
        self.graph_title_label.setMinimumHeight(60)
        layout.addWidget(self.graph_title_label) # Menambahkan Label judul pada layout.
            
        # Membuat ComboBox Pilih Grafik untuk memilih grafik dan pengaturan ComboBox Pilih Grafik.
        self.graph_selector = QComboBox()
        font2 = QFont(self.font_families[2],10) #Arial
        font2.setBold(True)
        self.graph_selector.setFont(font2)
        self.graph_selector.setStyleSheet(u"QComboBox {\n"
        "    background-color: rgb(54, 168, 206); /* Warna latar belakang combo box */\n"
        "    color: rgb(255, 255, 255); /* Warna teks */\n"
        "    border: 2px solid rgb(30, 144, 180); /* Border yang lebih gelap dari warna latar belakang */\n"
        "    border-radius: 8px; /* Sudut dibulatkan */\n"
        "    padding: 5px;\n"
        "}\n"
        "\n"
        "QComboBox::drop-down {\n"
        "    border-left: 2px solid rgb(30, 144, 180); /* Border lebih gelap pada sisi kiri dropdown */\n"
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
        "    background-color: rgb(54, 168, 206); /* Warna latar belakang item list */\n"
        "    selection-background-color: rgba(30, 144, 180, 150); /* Warna latar belakang item yang dipilih dengan transparansi */\n"
        "    color: rgb(255, 255, 255); /* Warna teks item */\n"
        "    border-radius: 8px; /* Sudut dibulatkan untuk item list */\n"
        "}\n"
        "")
        self.graph_selector.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Grafik", None))
        self.graph_selector.addItems(["Grafik Nilai pH", "Grafik Nilai TDS", "Grafik Nilai Suhu", "Grafik Nilai Water Level"])
        self.graph_selector.currentIndexChanged.connect(self.update_graph)
        layout.addWidget(self.graph_selector) # Menambahkan ComboBox Pilih Grafik pada layout.
        
        # Membuat ComboBox Pilih Waktu untuk memilih grafik dan pengaturan ComboBox Pilih Waktu.
        self.graph_selector_date = QComboBox()
        font2 = QFont(self.font_families[2],10) #Arial
        font2.setBold(True)
        self.graph_selector_date.setFont(font2)
        self.graph_selector_date.setStyleSheet(u"QComboBox {\n"
        "    background-color: rgb(54, 168, 206); /* Warna latar belakang combo box */\n"
        "    color: rgb(255, 255, 255); /* Warna teks */\n"
        "    border: 2px solid rgb(30, 144, 180); /* Border yang lebih gelap dari warna latar belakang */\n"
        "    border-radius: 8px; /* Sudut dibulatkan */\n"
        "    padding: 5px;\n"
        "}\n"
        "\n"
        "QComboBox::drop-down {\n"
        "    border-left: 2px solid rgb(30, 144, 180); /* Border lebih gelap pada sisi kiri dropdown */\n"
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
        "    background-color: rgb(54, 168, 206); /* Warna latar belakang item list */\n"
        "    selection-background-color: rgba(30, 144, 180, 150); /* Warna latar belakang item yang dipilih dengan transparansi */\n"
        "    color: rgb(255, 255, 255); /* Warna teks item */\n"
        "    border-radius: 8px; /* Sudut dibulatkan untuk item list */\n"
        "}\n"
        "")
        self.graph_selector_date.setPlaceholderText(QCoreApplication.translate("Form", u"Pilih Waktu Data", None))
        self.graph_selector_date.addItems(["Data Terbaru (Hari Ini atau Kemarin)", "Data Keseluruhan"])
        self.graph_selector_date.currentIndexChanged.connect(self.update_graph)
        layout.addWidget(self.graph_selector_date) # Menambahkan ComboBox Pilih Waktu pada layout.

        # Membuat Graik menggunakan PlotWidget
        self.graphWidget = pg.PlotWidget()
        self.graphWidget.setBackground((255,255, 255))

        # Mengubah warna sumbu dan teks sumbu ke putih agar kontras dengan latar belakang
        axis_pen = pg.mkPen(color='black', width=1.5)  # 'w' untuk warna putih
        text_pen = pg.mkPen(color='black')  # Warna teks putih
        self.graphWidget.getAxis('left').setPen(axis_pen)
        self.graphWidget.getAxis('left').setTextPen(text_pen)
        self.graphWidget.getAxis('bottom').setPen(axis_pen)
        self.graphWidget.getAxis('bottom').setTextPen(text_pen)
        layout.addWidget(self.graphWidget) # Menambahkan Grafik pada layout.
    
        # Membuat Button Close Button 
        self.closeButton = QPushButton("Close")
        self.closeButton.setFont(font2)
        self.closeButton.setMinimumHeight(25)
        self.closeButton.setMaximumWidth(90)
        self.closeButton.setMinimumWidth(90)
        self.closeButton.setStyleSheet(u"QPushButton{\n"
        "	border:none;\n"
        "	border-radius:8px;\n"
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
        
        #Menghubungkan button close dengan fungsi close.
        self.closeButton.clicked.connect(self.close) 
        layout.addWidget(self.closeButton, alignment=Qt.AlignCenter) # Menambahkan Button Close pada layout.
        
        self.legend = None #Variabel untuk cek apakah ada legend atau tidak.
        
        # Tampilkan grafik pertama secara default
        self.update_graph()
        
    # Method untuk mengupdate Isi dari Grafik.
    def update_graph(self):
        # Hapus grafik sebelumnya
        self.graphWidget.clear()

        # Hapus legend jika ada item di dalamnya
        if self.legend:
            for item in self.legend.items[:]:  # Iterasi pada salinan list item
                self.legend.removeItem(item[1].text)  # Hapus setiap item berdasarkan label

        # Tambahkan legend baru (pastikan hanya ada satu instance legend)
        if not self.legend:
            self.legend = self.graphWidget.addLegend()

        # Dapatkan grafik yang dipilih dari combobox
        selected_graph_type = self.graph_selector_date.currentText()

        # Periksa pilihan yang dipilih
        if selected_graph_type == "Data Terbaru (Hari Ini atau Kemarin)":
            # Plot 10 data terbaru pada hari terakhir
            self.plot_today_data(self.graph_selector.currentText())
        elif selected_graph_type == "Data Keseluruhan":
            # Plot 20 data terbaru secara keseluruhan
            self.plot_recent_data(self.graph_selector.currentText())

    # Method untuk plot 20 data terbaru   
    def plot_recent_data(self, selected_graph):
        """Plot 20 data terbaru secara keseluruhan dengan warna berbeda tiap hari pada satu grafik, dengan legend per tanggal."""
        csv_file_path = self.resource_path('database\\sensor_data.csv')
        timestamps_all = []
        y_values_all = []
        y_label = "Data"  # Inisialisasi y_label default

        try:
            with open(csv_file_path, mode='r') as file:
                csv_reader = csv.DictReader(file)
                rows = list(csv_reader)

                # Ambil 20 baris terbaru secara keseluruhan
                recent_rows_all = rows[-20:] if len(rows) >= 20 else rows
                previous_date = None  # Untuk melacak perubahan tanggal pada data
                segment_start = 0      # Penanda awal segmen

                # Bersihkan widget dan aktifkan legend
                self.graphWidget.clear()
                legend = self.graphWidget.addLegend()

                colors = [
                    (54, 168, 206),    # Biru cerah
                    (220, 20, 60),     # Crimson (merah agak gelap)
                    (50, 205, 50),     # Hijau terang (Lime Green)
                    (238, 130, 238),   # Ungu terang (Violet)
                    (255, 165, 0)      # Oranye cerah (Orange)
                ]

                segment_index = 0  # Untuk mengontrol pemilihan warna per segmen

                for idx, row in enumerate(recent_rows_all):
                    timestamp = datetime.strptime(row['Timestamp'], "%Y-%m-%d %H:%M:%S")
                    date_str = timestamp.strftime("%Y-%m-%d")
                    time_str = timestamp.strftime("%H:%M")
                    timestamps_all.append(time_str)  # Simpan waktu untuk sumbu X

                    # Tentukan nilai Y berdasarkan pilihan grafik
                    if selected_graph == "Grafik Nilai pH":
                        y_values_all.append(float(row['PH']))
                        y_label = "pH"
                    elif selected_graph == "Grafik Nilai TDS":
                        y_values_all.append(float(row['TDS']))
                        y_label = "TDS"
                    elif selected_graph == "Grafik Nilai Suhu":
                        y_values_all.append(float(row['Suhu']))
                        y_label = "Suhu (°C)"
                    elif selected_graph == "Grafik Nilai Water Level":
                        y_values_all.append(float(row['Water Level']))
                        y_label = "Water Level (%)"

                    # Cek jika tanggal berubah, plot segmen dengan warna berbeda dan tambahkan legend
                    if previous_date is not None and previous_date != date_str:
                        color = colors[segment_index % len(colors)]
                        pen = pg.mkPen(color=color, width=4)

                        # Plot segmen sebelumnya
                        self.graphWidget.plot(range(segment_start, idx), y_values_all[segment_start:idx], pen=pen)

                        # Tambahkan legend dengan warna dan label tanggal
                        legend.addItem(pg.PlotDataItem(pen=pen), previous_date)

                        segment_start = idx  # Perbarui awal segmen
                        segment_index += 1  # Perbarui indeks warna untuk segmen berikutnya

                    previous_date = date_str

                # Plot segmen terakhir
                color = colors[segment_index % len(colors)]
                pen = pg.mkPen(color=color, width=4)
                self.graphWidget.plot(range(segment_start, len(timestamps_all)), y_values_all[segment_start:], pen=pen)
                legend.addItem(pg.PlotDataItem(pen=pen), previous_date)  # Tambahkan tanggal terakhir ke legend


            # Set label sumbu Y
            self.graphWidget.setLabel("left", y_label, **{"color": "black", "font-size": "14px"})

            # Set label sumbu X dengan waktu
            x_ticks = [(i, timestamps_all[i]) for i in range(len(timestamps_all))]
            x_axis = self.graphWidget.getAxis("bottom")
            x_axis.setTicks([x_ticks])

        except Exception as e:
            print(f"Error membaca file CSV untuk data keseluruhan: {e}")

    # Method untuk plot 10 data terbaru hari ini/ kemarin
    def plot_today_data(self, selected_graph):
        """Plot 10 data terbaru untuk hari ini, atau hari kemarin jika hari ini tidak ada data."""
        csv_file_path = self.resource_path('database\\sensor_data.csv')
        timestamps = []
        y_values = []

        current_date = datetime.now().date()
        yesterday_date = current_date - timedelta(days=1)

        try:
            with open(csv_file_path, mode='r') as file:
                csv_reader = csv.DictReader(file)
                rows = list(csv_reader)

                # Filter data untuk hari ini
                recent_rows = [row for row in rows if datetime.strptime(row['Timestamp'], "%Y-%m-%d %H:%M:%S").date() == current_date]

                # Jika hari ini tidak ada data, ambil data hari kemarin
                if not recent_rows:
                    recent_rows = [row for row in rows if datetime.strptime(row['Timestamp'], "%Y-%m-%d %H:%M:%S").date() == yesterday_date]

                # Ambil 10 data terbaru
                recent_rows = recent_rows[-10:] if len(recent_rows) >= 10 else recent_rows

                for row in recent_rows:
                    timestamp = datetime.strptime(row['Timestamp'], "%Y-%m-%d %H:%M:%S")
                    time_str = timestamp.strftime("%H:%M")
                    timestamps.append(time_str)

                    # Ambil nilai berdasarkan pilihan grafik
                    if selected_graph == "Grafik Nilai pH":
                        y_values.append(float(row['PH']))
                        y_label = "pH"
                    elif selected_graph == "Grafik Nilai TDS":
                        y_values.append(float(row['TDS']))
                        y_label = "TDS (ppm)"
                    elif selected_graph == "Grafik Nilai Suhu":
                        y_values.append(float(row['Suhu']))
                        y_label = "Suhu (°C)"
                    elif selected_graph == "Grafik Nilai Water Level":
                        y_values.append(float(row['Water Level']))
                        y_label = "Water Level (cm)"

            # Plot data
            self.graphWidget.clear()  # Hapus plot sebelumnya
            # Ambil tanggal yang relevan untuk label
            graph_label = f"Data Terbaru {current_date}" if recent_rows else f"Data Terbaru {yesterday_date}"

            # Plot data dengan label yang sudah diperbarui
            self.graphWidget.plot(range(len(timestamps)), y_values, pen=pg.mkPen(color=(54, 168, 206), width=4, style=Qt.DashLine), name=graph_label)
            
            # Set label sumbu X dengan waktu yang sesuai
            x_ticks = [(i, timestamps[i]) for i in range(len(timestamps))]
            x_axis = self.graphWidget.getAxis("bottom")
            x_axis.setTicks([x_ticks])

            # Set label sumbu X
            self.graphWidget.setLabel("bottom", "Waktu", **{"color": "black", "font-size": "14px"})
            self.graphWidget.setLabel("left", y_label, **{"color": "black", "font-size": "14px"})

        except Exception as e:
            print(f"Error membaca file CSV: {e}")

    # Method untuk memuat font yang digunakan.
    def load_custom_fonts(self, font_paths):
        """Memuat font dari daftar path yang diberikan, lalu menambahkan font tersebut ke aplikasi.Mengembalikan daftar nama keluarga font yang berhasil dimuat."""
        font_families = []
        for path in font_paths:
                font_id = QFontDatabase.addApplicationFont(path) # Menambahkan Font
                families = QFontDatabase.applicationFontFamilies(font_id)
                if families:
                        font_families.append(families[0])  # Ambil nama keluarga font pertama
                else:
                        print(f"Font tidak ditemukan atau gagal dimuat: {path}")
                        # Font tidak ikut di repo (lisensi), pakai font sistem sebagai cadangan.
                        nama = os.path.splitext(os.path.basename(path.replace("\\", "/")))[0]
                        font_families.append(nama.title())
        return font_families
    
    # Method yang digunakan memastikan file dapat ditemukan.
    def resource_path(self, relative_path):
        """ Mengonversi path relatif menjadi path absolut. Berguna untuk memastikan file dapat ditemukan dari direktori aplikasi saat ini. """
        base_path = os.path.abspath(".")  # Mengatur ke directory saat ini. 
        return os.path.join(base_path, relative_path)

# Class untuk GUI Halaman Kedua.
class InfoWidget(QWidget, Date):
    def __init__(self, main_window):
        super(InfoWidget, self).__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.main_window = main_window  # Reference ke MainWindow
        
        self.info_item = 0  # Menyimpan pilihan font yang akan digunakan. 

        # Tombol Button Close ditekan maka aplikasi tertutup.
        self.ui.btn_close.clicked.connect(self.close_all) 
        # Tombol Button Info ditekan maka akan berganti halaman GUI.
        self.ui.btn_info.clicked.connect(self.switch_to_main_window)
        # Tombol Button Minimize ditekan maka akan Minimize Aplikasi
        self.ui.btn_minimize.clicked.connect(self.main_window.showMinimized)
        # Tombol Button Maximize ditekan maka akan Maximize Aplikasi
        self.ui.btn_maximize.clicked.connect(self.main_window.showMaximized)
        # Tombol Button Contact ditekan maka akan membuka Website Helber.
        self.ui.contact.clicked.connect(self.open_contact_website)
    
        # Memanggil Method untuk Load Lokasi dan Nomor dari file JSON.
        self.load_locations_and_numbers()

        # Mengatur waktu untuk mengupdate waktu dan tanggal pada label.
        self.timer = QTimer(self)
        self.timer.timeout.connect(lambda: self.update_time(self.ui.date_label)) 
        self.timer.start(1000)  # Update waktu setiap 1 detik.
    
        # Connect ComboBox signal to the slot
        # Menghubungkan ComboBox Choose Information dengan Slot untuk menghupdate label Informasi.
        self.ui.choose_information.currentIndexChanged.connect(self.update_information_label)
        # Mengatur teks agar tidak melebih batas ukuran label.
        self.ui.label_information_2.setWordWrap(True) 
        
        
        # Mengatur agar inputLokasi tidak bisa digunakan (disabled) sehingga user harus mengisi nomor terlebih dahulu
        self.ui.inputLokasi.setEnabled(False)
        # Menambahkan listener untuk inputNomor agar ketika tombol Enter ditekan, memeriksa apakah nomor sudah diisi
        self.ui.inputNomor.returnPressed.connect(self.check_nomor_filled)
        # Menambahkan listener untuk inputNomor agar ketika tombol Enter ditekan, data nomor disimpan
        self.ui.inputNomor.returnPressed.connect(self.save_data_nomor)
        # Menambahkan listener untuk inputLokasi agar ketika tombol Enter ditekan, data lokasi disimpan
        self.ui.inputLokasi.returnPressed.connect(self.save_lokasi_data)
        # Menambahkan listener untuk inputLokasi agar ketika tombol Enter ditekan, lokasi dan nomor di ComboBox dimuat
        self.ui.inputLokasi.returnPressed.connect(self.load_locations_and_numbers)
        # Menambahkan listener untuk inputLokasi agar ketika tombol Enter ditekan, memeriksa apakah nomor sudah diisi
        self.ui.inputLokasi.returnPressed.connect(self.check_nomor_filled)
        # Menambahkan listener untuk tombol btn_hapuslokasinomor agar ketika diklik, item yang dipilih dihapus
        # Ketika Button hapus lokasi ditekan maka akan menghapus item (Nomor dan Lokasi) yang dipilih.
        self.ui.btn_hapuslokasinomor.clicked.connect(self.delete_selected_item)
        
        # Memanggil method untuk mengupdate Status Koneksi.
        self.update_connection_status()
        
        # Memanggil fungsi untuk mengatur font pada label Informasi.
        self.set_information_font()
        
        # Menggunakan fungsi dari UIFunctions
        UIFunctions.uiDefinitions(self)  
         
    # Method yang digunakan memastikan file dapat ditemukan.
    def resource_path(self, relative_path):
        """ Mengonversi path relatif menjadi path absolut. Berguna untuk memastikan file dapat ditemukan dari direktori aplikasi saat ini. """
        base_path = os.path.abspath(".")  # Mengatur ke directory saat ini. 
        return os.path.join(base_path, relative_path)
        
    # Method yang digunakan untuk berganti halaman GUI dari MainWindow ke InfoWidget.
    def switch_to_main_window(self):  
        print("Switching to MainWindow")
        self.main_window.ui.stacked_widget.setCurrentIndex(0) 
        
    # Method yang digunakan untuk membuka Website Helber menggunakan WebBrowser.
    def open_contact_website(self):
        webbrowser.open("https://helber.co.id/#contact")
        
    # Method yang digunakan untuk menutup aplikasi.
    def close_all(self): 
        QCoreApplication.instance().quit()
    
    # Method yang digunakan untuk mengatur font yang digunakan pada label Informasi.
    def set_information_font(self): 
        id = QFontDatabase.addApplicationFont(self.resource_path("font\\FRAMDCN.TTF"))
        families = QFontDatabase.applicationFontFamilies(id) or ["Franklin Gothic Medium"]
        
        if self.info_item == 0:
            font = QFont(families[0], 18)  # Ganti "Arial" dan 12 sesuai keinginan
        elif self.info_item == 1:
            font = QFont(families[0], 18)  # Ganti "Arial" dan 12 sesuai keinginan
            
        print(f"Setting font for info_item = {self.info_item}")
        self.ui.label_information_2.setFont(font)  # Atur font untuk label_information_2
        self.ui.label_information_2.setStyleSheet("color: rgb(0, 87, 151);")
        
        self.ui.label_connection.setFont(QFont(families[0], 20))  # Atur font untuk label_connection
        self.ui.label_connection.setStyleSheet("color: rgb(0, 87, 151);")
        
    # Method yang digunakan untuk mengupdate label Informasi.
    def update_information_label(self):
        # Mengambil teks yang sedang dipilih dari ComboBox
        selected_item = self.ui.choose_information.currentText()
        
        # Mengupdate label informasi berdasarkan Item yang dipilih
        if selected_item == "Grafik History Data":
            self.show_graph_dialog()            
        elif selected_item == "Infomasi Alat":
            self.info_item = 0
            self.ui.label_information_2.setText("Alat ini bertujuan untuk memonitoring kualitas air tandon berbasis GSM dan Solar PV. Parameter yang diukur berupa Suhu, pH, TDS (Total Zat Padat pada Air), dan Ketinggian Air pada Tandon. Alat ini memanfaatkan modul GSM untuk berkomunikasi.")
        elif selected_item == "Informasi Sensor":
            self.info_item = 0
            self.ui.label_information_2.setText("Sensor yang digunakan: \n\t 1. Sensor TDS: Mengukur total zat padat pada air \n\t 2. Sensor DS18B20: Mengukur suhu air. \n\t 3. Sensor pH 4052C: Mengukur nilai pH air. \n\t 4. Sensor AJ-SR04M: Mengukur ketinggian air.")
        elif selected_item == "History Data":
            self.info_item = 1
            # Memanggil fungsi untuk menampilkan data dari CSV
            history_data = self.get_history_data()
            if history_data:
                self.ui.label_information_2.setText(history_data)
                self.ui.label_information_2.setWordWrap(True)
            else:
                self.ui.label_information_2.setText("Belum ada riwayat data yang tersedia.")
        else:
            self.ui.label_information_2.setText("")
        
        self.set_information_font() # Memanggil fungsi untuk mengatur font.
        
    # Method yang digunakan untuk  menampilkan grafik. 
    def show_graph_dialog(self):
        # Inisialisasi dan tampilkan dialog grafik
        graph_dialog = GraphDialog(self)
        graph_dialog.exec()     
        self.ui.choose_information.setCurrentIndex(-1)      
    
    # Method yang digunakan mengambil data dari file csv.
    def get_history_data(self, num_lines=10):
        # Path file CSV
        csv_file_path = self.resource_path('database\\sensor_data.csv')

        # Cek apakah ada file.
        if os.path.exists(csv_file_path):
            try:
                # Membaca isi file CSV
                with open(csv_file_path, mode='r') as file:
                    csv_reader = list(csv.reader(file))  # Ubah ke list untuk akses lebih mudah
                    
                    # Ambil header
                    headers = csv_reader[0]
                    
                    # Pastikan jumlah baris data tidak lebih dari yang tersedia
                    data_rows = csv_reader[1:]  # Exclude header
                    recent_data = data_rows[-min(num_lines, len(data_rows)):]  # Ambil baris terbaru yang tersedia
                    recent_data = recent_data[::-1]  # Balik urutan untuk menampilkan dari yang terbaru
                    
                    # String awal untuk header informasi
                    data_string = "Riwayat Data Pengukuran Air Tandon\n"
                    
                    # Mengambil tanggal dari baris terakhir
                    if recent_data:
                        last_timestamp = recent_data[0][0].split(" ")[0]  # Ambil tanggal dari Timestamp
                        data_string += f"Tanggal:  {last_timestamp}\n\n"
                        data_string += "Pukul\t\tpH\tTDS (ppm)      Suhu (°C)\tWater Level (%)\n"
                    
                        # Loop untuk menambahkan data dari baris terbaru
                        for row in recent_data:
                            # Mengambil waktu dari Timestamp dan data lainnya
                            time = row[0].split(" ")[1]  # Ambil waktu dari Timestamp
                            ph = row[3]
                            tds = row[4]
                            suhu = row[5]
                            water_level = row[6]
                            data_string += f"{time}\t{ph}\t  {tds}\t\t{suhu}\t\t{water_level}\n"
                    else:
                        data_string += "Tidak ada data tersedia.\n"
                    
                    # Kembalikan string data yang sudah jadi
                    return data_string
            except Exception as e:
                print(f"Error membaca file CSV: {e}")
                return None
        else:
            return None

    # Method yang digunakan untuk menyimpan lokasi data yang diinputkan oleh user.
    def save_lokasi_data(self):
        # Mengambil input dari QLineEdit
        lokasi_baru = self.ui.inputLokasi.text().strip()

        # Cek apakah input kosong
        if lokasi_baru == "":
            print("Lokasi tidak boleh kosong.")
            return

        # Load data dari file JSON (jika ada).
        file_path = self.resource_path('database\\lokasi_data.json')
        try:
            if os.path.exists(file_path):
                with open(file_path, 'r') as file:
                    lokasi_data = json.load(file)
            else:
                lokasi_data = {"locations": []}  # Jika file tidak ada, buat data kosong
        except Exception as e:
            print(f"Error membaca file JSON: {e}")
            lokasi_data = {"locations": []}

        # Tambahkan lokasi baru ke dalam data (hindari duplikat)
        if lokasi_baru not in lokasi_data["locations"]:
            lokasi_data["locations"].append(lokasi_baru)

        # Simpan data ke file JSON
        try:
            with open(file_path, 'w') as file:
                json.dump(lokasi_data, file, indent=4)
            print(f"Lokasi '{lokasi_baru}' berhasil disimpan.")
        except Exception as e:
            print(f"Error menyimpan file JSON: {e}")

        # Kosongkan input setelah disimpan
        self.ui.inputLokasi.clear()
        
        # Memanggil method untuk load data lokasi yang diinput. 
        self.main_window.load_location_data()

    # Method yang digunakan untuk menyimpan nomor yang diinputkan oleh user. 
    def save_data_nomor(self):
        # Mengambil input dari QLineEdit
        nomor_baru = self.ui.inputNomor.text().strip()

        # Cek apakah input kosong
        if nomor_baru == "":
            print("Nomor tidak boleh kosong.")
            return

        # Load data dari file JSON (jika ada)
        file_path = self.resource_path('database\\data_nomor.json')
        try:
            if os.path.exists(file_path):
                with open(file_path, 'r') as file:
                    data_nomor = json.load(file)
            else:
                data_nomor = {"nomor": []}  # Jika file tidak ada, buat data kosong
        except Exception as e:
            print(f"Error membaca file JSON: {e}")
            data_nomor = {"nomor": []}

        # Tambahkan lokasi baru ke dalam data (hindari duplikat)
        if nomor_baru not in data_nomor["nomor"]:
            data_nomor["nomor"].append(nomor_baru)

        # Simpan data ke file JSON
        try:
            with open(file_path, 'w') as file:
                json.dump(data_nomor, file, indent=4)
            print(f"Nomor '{nomor_baru}' berhasil disimpan.")
        except Exception as e:
            print(f"Error menyimpan file JSON: {e}")
        
        # Kosongkan input setelah disimpan
        self.ui.inputNomor.clear()
        
    # Method yang digunakan untuk mengload nomr dan lokasi dari file JSON.
    def load_locations_and_numbers(self):
        lokasi_file = self.resource_path('database\\lokasi_data.json')
        nomor_file = self.resource_path('database\\data_nomor.json')

        with open(lokasi_file, 'r') as file:
            lokasi_data = json. load(file)

        with open(nomor_file, 'r') as file:
            nomor_data = json.load(file)

        # Mengosongkan ComboBox Hapus Lokasi dan Nomor sebelum menambah data baru.
        self.ui.lokasinomor.clear()

        # Periksa apakah data valid dan apakah panjang kedua daftar cocok.
        if len(lokasi_data['locations']) == len(nomor_data['nomor']):
            # Gabungkan lokasi dan nomor ke dalam format "Lokasi - Nomor"
            for location, nomor in zip(lokasi_data['locations'], nomor_data['nomor']):
                self.ui.lokasinomor.addItem(f"{location} - {nomor}")
        else:
            print("Jumlah lokasi dan nomor tidak cocok!")
            
    # Method yang digunakan untuk cek apakah inputNomor kosong tidak, jika kosong maka akan Disable.
    def check_nomor_filled(self):
        # Periksa apakah inputNomor tidak kosong
        if self.ui.inputNomor.text().strip() != "":
            print("Masuk Nomornya")
            self.ui.inputLokasi.setEnabled(True)  # Aktifkan inputLokasi
        else:
            self.ui.inputLokasi.setEnabled(False)  # Tetap nonaktif jika kosong

    # Method yang digunakan untuk menghapus lokasi dan nomor yang dipilih pada combobox.       
    def delete_selected_item(self):
        selected_item = self.ui.lokasinomor.currentText()  # Mendapatkan item yang dipilih dari combobox
        if selected_item:
            lokasi, nomor = selected_item.split(" - ")
            # Memanggil method yang digunakan untuk menghapus nomor dan lokasi dari file JSON.
            self.remove_location_and_number(lokasi, nomor) 

    # Method yang digunakan untuk menghapus lokasi dan nomor dari file JSON.
    def remove_location_and_number(self, lokasi, nomor):
        lokasi_file = self.resource_path('database\\lokasi_data.json')
        nomor_file = self.resource_path('database\\data_nomor.json')

        # Membaca file JSON lokasi dan nomor
        with open(lokasi_file, 'r') as file:
            lokasi_data = json.load(file)

        with open(nomor_file, 'r') as file:
            nomor_data = json.load(file)

        # Menghapus lokasi dan nomor yang sesuai
        if lokasi in lokasi_data['locations']:
            lokasi_data['locations'].remove(lokasi)
        
        if nomor in nomor_data['nomor']:
            nomor_data['nomor'].remove(nomor)

        # Menyimpan kembali file JSON yang telah diperbarui
        with open(lokasi_file, 'w') as file:
            json.dump(lokasi_data, file, indent=4)

        with open(nomor_file, 'w') as file:
            json.dump(nomor_data, file, indent=4)

        # Memperbarui combobox setelah penghapusan
        self.load_locations_and_numbers()
        self.main_window.load_location_data()
        print(f"Lokasi '{lokasi}' dan Nomor '{nomor}' berhasil dihapus.")

    # Method yang digunakan untuk mengupdate label Statsus Koneksi. 
    def update_connection_status(self):
        # Memperbaharui Status Modul Receiver
        if self.main_window.statusArduino == 1:
            receiver_text = QCoreApplication.translate("Form", u"Desk Transceiver Module - Connected", None)
        else:
            receiver_text = QCoreApplication.translate("Form", u"Desk Transceiver Module - Disconnected", None)

        # Memperbaharui Status Data Logging
        if self.main_window.statusLogging == 1:
            logging_text = QCoreApplication.translate("Form", u"Data Logging - Active", None)
        else:
            logging_text = QCoreApplication.translate("Form", u"Data Logging - Inactive", None)

        # Mengabungkan Teks Status Koneksi dan Data Logging.
        self.ui.label_connection.setText(f"{receiver_text}\n\n{logging_text}")
        self.ui.label_connection.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
     
# Class untuk GUI Halaman Pertama (Halaman Utama).
class MainWindow(QMainWindow, Date):
    def __init__(self):
        QMainWindow.__init__(self)
        
        # Inisialisasi tampilan GUI utama/ Halaman Pertama
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Mengatur Judul Aplikasi
        self.setWindowTitle("Smart Tank")
        
        # Mengatur Icon Aplikasi
        pixmap = QPixmap(self.resource_path("images\\iconApp.png"))
        icon = QIcon(pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.setWindowIcon(icon)
                  
        # Memanggil Method untuk mengload data lokasi dari file JSON.
        self.load_location_data()
        
         # Menghubungkan sinyal perubahan index pada ComboBox lokasi ke fungsi update
        self.ui.choose_lokasi.currentIndexChanged.connect(self.update_pilihan)
        
        # Button Update Data ditekan maka akan mengirim nomor ke receiver. 
        self.ui.btn_update_data.clicked.connect(self.send_current_number_to_arduino)
        
        # Status awal dari button update data. 
        self.update_pilihan()
        
        # Inisialisai status port dan status data logging
        self.previous_ports = []
        self.statusArduino = 0  # 0 untuk disconnected, 1 untuk connected
        self.statusLogging = 0  # 0 untuk off, 1 untuk active
        
        # Inisialisasi nomor yang akan dikirim ke receiver. 
        self.currentNumber = 0
        
        # Variabel yang digunakan untuk menyimpan lokasi terakhir.
        self.last_location = None
        
        self.serial_port = None

        # Inisialisasi nilai awal pembacaan sensor.
        self.suhu = 0.0
        self.tds = 0
        self.ph = 0.0
        self.water_level = 0.0

        # Set default values to UI labels
        # Menampilkan nilai default pembacaan sensor pada label di GUI.
        self.ui.ph_value_label.setText(f"{self.ph:.2f}")
        self.ui.suhu_value_label.setText(f"{self.suhu:.2f}°")
        self.ui.tds_value_label.setText(f"{self.tds:.2f}")
        self.ui.water_label.setText(f"{self.water_level:.2f}%")
        self.ui.water_bar_label.setValue(0)
        
        # Menampilkan status default pembacaan sensor pada label di GUI.
        self.ui.tds_status_label.setText(QCoreApplication.translate("MainWindow", "---", None))
        self.ui.ph_status_label.setText(QCoreApplication.translate("MainWindow", "---", None))
        self.ui.suhu_status_label.setText(QCoreApplication.translate("MainWindow", "---", None))
        
        # Inisialisasi QStackedWidget dan tambahkan ke layout
        self.ui.stacked_widget = QStackedWidget(self)
        self.setCentralWidget(self.ui.stacked_widget)  # Menjadikan stacked widget sebagai widget utama

         # Membuat widget kontainer untuk tampilan utama dan menambahkannya ke stacked widget
        self.main_window_container = QWidget()
        self.main_window_container.setLayout(self.ui.centralwidget.layout())  # Menggunakan layout yang ada
        self.ui.stacked_widget.addWidget(self.main_window_container)

        # Membuat InfoWidget dan menambahkannya ke stacked widget
        self.info_widget = InfoWidget(self)
        self.ui.stacked_widget.addWidget(self.info_widget)
        
        # Mengatur timer untuk memperbarui label tanggal dan waktu
        self.timer = QTimer(self)
        self.timer.timeout.connect(lambda: self.update_time(self.ui.date_label)) 
        self.timer.start(1000)  # Memeriksa setiap 1 detik
        
        # Memulai timer untuk memeriksa port baru secara berkala
        self.port_check_timer = QTimer(self)
        self.port_check_timer.timeout.connect(self.check_port)
        self.port_check_timer.start(5000)  # Memeriksa setiap 5 detik
        self.check_port()
        
         # Timer untuk reset status data
        self.reset_timer = QTimer(self)
        self.reset_timer.setInterval(60000)  # 60 detik (60000 milidetik)
        self.reset_timer.timeout.connect(self.reset_data_status)
        self.reset_timer.start()
        
        # Fungsi untuk memindahkan jendela
        def moveWindow(event):
            if UIFunctions.returnStatus() == 1:
                UIFunctions.maximize_restore(self)

            if event.buttons() == Qt.LeftButton:
                # Menggunakan globalPosition() dan konversi ke QPoint
                self.move(self.pos() + event.globalPosition().toPoint() - self.dragPos)
                self.dragPos = event.globalPosition().toPoint()
                event.accept()
                
        # Mengatur bar judul untuk memindahkan jendela
        self.ui.top_bar.mouseMoveEvent = moveWindow

        # Set UI Definitions
        UIFunctions.uiDefinitions(self)  # Menggunakan fungsi dari UIFunctions

        # Tombol Button Info ditekan maka akan berganti halaman GUI.
        self.ui.btn_info.clicked.connect(self.open_info_widget)
        
        # Memastikan tombol update data diperbarui dengan pilihan yang dipilih
        self.update_pilihan()

        # Menggunakan frame_gps untuk menampung QWebEngineView
        self.web_view = QWebEngineView(self.ui.widget_gps)
        self.web_view.setGeometry(0, 0, self.ui.widget_gps.width(), self.ui.widget_gps.height())
        self.web_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        # Memperbarui widget GPS
        self.ui.widget_gps.update()

        # Sinyal untuk menangani event resize untuk QWebEngineVioew
        self.ui.widget_gps.resizeEvent = self.resize_web_view
        
        # Menampilkan jendela utama dalam mode maksimal
        self.showMaximized()

    # Method yang digunakan memastikan file dapat ditemukan.
    def resource_path(self, relative_path):
        """ Mengonversi path relatif menjadi path absolut. Berguna untuk memastikan file dapat ditemukan dari direktori aplikasi saat ini. """
        base_path = os.path.abspath(".")  # Mengatur ke directory saat ini. 
        return os.path.join(base_path, relative_path)
    
    # Method untuk menangani event klik mouse
    def mousePressEvent(self, event):
        # Memeriksa apakah tombol yang ditekan adalah tombol kiri mouse
        if event.button() == Qt.LeftButton:
            # Menyimpan posisi global mouse saat ini untuk digunakan dalam memindahkan jendela
            self.dragPos = event.globalPosition().toPoint()

    # Method untuk membuka InfoWidget
    def open_info_widget(self):
        print("Switching to InfoWidget")

        # Beralih ke InfoWidget pada QStackedWidget dengan mengatur index ke 1
        self.ui.stacked_widget.setCurrentIndex(1)
        
    # Method yang digunakan untuk debugging nomor telepon yang tersimpan. 
    def debugNumber(self):
        print(f"Current phone number (self.currentNumber): {self.currentNumber}") 
    
    # Method yang digunakan untuk memuat data lokasi dari file JSON dan mengisi ComboBox
    def load_location_data(self):
        try:
            with open(self.resource_path("database\\lokasi_data.json"), "r") as file:
                data = json.load(file)
                locations = data.get("locations", [])
                self.ui.choose_lokasi.clear()  # Clear existing items
                self.ui.choose_lokasi.addItems(locations)  # Add locations from JSON
        except FileNotFoundError:
                print("File lokasi_data.json tidak ditemukan. Pastikan file ada.")
        except json.JSONDecodeError as e:
                print(f"Error membaca file JSON: {e}")

    #Method yang digunakan untuk memperbarui status button update.
    def update_pilihan(self):
        """Memperbarui status btn_update_data berdasarkan lokasi yang dipilih dan ambil nomor telepon"""
        selected_item = self.ui.choose_lokasi.currentText()
        
        if not selected_item or selected_item == "Pilih Lokasi":
            # Tidak ada lokasi yang dipilih, nonaktifkan tombol
            self.ui.btn_update_data.setEnabled(False)
        else:
            # Lokasi dipilih, aktifkan tombol
            self.ui.btn_update_data.setEnabled(True)

            self.last_location = None
            # Dapatkan nomor telepon yang sesuai dari lokasi yang dipilih
            phone_number = self.get_phone_number_by_location(selected_item)
            if phone_number:
                print(f"Phone number for {selected_item} is {phone_number}")
                self.currentNumber = phone_number
                
    # Method yang digunakan untuk mengambil nomor berdasarkan lokasi yang dipilih.
    def get_phone_number_by_location(self, location):
        """Ambil nomor telepon dari lokasi yang dipilih dari data_nomor.json"""
        try:
            with open(self.resource_path('database\\data_nomor.json'), 'r') as file:
                nomor_data = json.load(file)
            
            with open(self.resource_path('database\\lokasi_data.json'), 'r') as file:
                lokasi_data = json.load(file)

            # Memetakan lokasi ke nomor telepon yang benar
            locations = lokasi_data.get("locations", [])
            nomor_list = nomor_data.get("nomor", [])
            
            if location in locations:
                index = locations.index(location)
                return nomor_list[index] if index < len(nomor_list) else None

        except Exception as e:
            print(f"Error fetching phone number: {e}")
            return None

    # Method yang digunakan untuk menambahkan lokasi pada file JSOn.
    def add_new_location(self, new_location):
        try:
            with open(self.resource_path("database\\lokasi_data.json"), "r+") as file:
                data = json.load(file)
                locations = data.get("locations", [])
                
                if new_location not in locations:
                    locations.append(new_location)  # Add new location
                    data["locations"] = locations

                    # Menimpa file dengan data yang diperbarui
                    file.seek(0)
                    json.dump(data, file, indent=4)
                    file.truncate()

                    # Perbarui ComboBox dengan lokasi baru
                    self.ui.choose_lokasi.addItem(new_location)
                    print(f"Lokasi {new_location} ditambahkan.")
                else:
                    print(f"Lokasi {new_location} sudah ada.")
        except Exception as e:
            print(f"Error saat menambahkan lokasi baru: {e}")     
    
        
    def check_port(self):
        ports = list_ports.comports()
        available_ports = [port.device for port in ports]

        # Periksa port baru
        new_ports = set(available_ports) - set(self.previous_ports)

        if new_ports:
            try:
                # Coba buka port baru
                self.serial_port = serial.Serial(list(new_ports)[0], 19200, timeout=1)
                print(f"Port serial ditemukan dan dibuka: {self.serial_port.name}")
                self.statusArduino = 1
            except serial.SerialException as e:
                print(f"Error membuka port serial: {e}")
                self.serial_port = None
                self.statusArduino = 0
        elif available_ports:
            # Jika ada port lama, pastikan tetap terbuka
            if not self.serial_port or not self.serial_port.is_open:
                try:
                    self.serial_port = serial.Serial(available_ports[0], 19200, timeout=1)
                    print(f"Port serial dibuka kembali: {self.serial_port.name}")
                    self.statusArduino = 1
                except serial.SerialException as e:
                    print(f"Error membuka port serial: {e}")
                    self.serial_port = None
                    self.statusArduino = 0
        else:
            print("Port serial tidak ditemukan.")
            self.serial_port = None
            self.statusArduino = 0

        # Simpan port yang tersedia
        self.previous_ports = available_ports
        self.info_widget.update_connection_status()


    # Method yang digunakan untuk reset status data logging.
    def reset_data_status(self):
        self.statusLogging = 0

    # Method yang digunakan untuk mengupdate widget lokasi.
    def update_google_maps(self, latitude, longitude):
        current_location = (latitude, longitude)
        if self.last_location != current_location:
            print(f"Updating Google Maps with latitude: {latitude}, longitude: {longitude}")
            google_maps_url = f"https://www.google.com/maps/@{latitude},{longitude},15z?hl=id&output=embed"
            self.web_view.setUrl(QUrl(google_maps_url))
            # Simpan lokasi saat ini sebagai lokasi terakhir
            self.last_location = current_location
        else:
            print("Lokasi tidak berubah, tidak memperbarui Google Maps.")

    # Method yang digunakan untuk menyesuaikan ukuran QWebEngineView saat widget di-resize
    def resize_web_view(self, event):
        self.web_view.resize(event.size())
    
    # Method yang digunakan untuk mengupdate label data.    
    def update_labels_with_latest_data(self):
        # Path file CSV
        csv_file_path = self.resource_path('database\\sensor_data.csv')
        
        # Cek apakah file ada
        if os.path.exists(csv_file_path):
            try:
                # Membaca isi file CSV dan mengambil baris terakhir
                with open(csv_file_path, mode='r') as file:
                    csv_reader = list(csv.reader(file))
                    
                    if len(csv_reader) > 1:  # Pastikan ada data selain header
                        latest_data = csv_reader[-1]  # Ambil baris terakhir

                        # Ekstrak data dari baris terakhir
                        timestamp, latitude, longitude, ph, tds, suhu, water_level = latest_data
                        
                        # Update label GUI
                        self.ui.ph_value_label.setText(f"{float(ph):.2f}")
                        self.ui.suhu_value_label.setText(f"{float(suhu):.2f}°")
                        self.ui.tds_value_label.setText(f"{int(tds):d}")
                        self.ui.water_label.setText(f"{float(water_level):.2f}%")

                        # Assuming the maximum water level is 100 cm
                        max_water_level = 100.0
                        progress_value = min(100, (float(water_level) / max_water_level) * 100)
                        self.ui.water_bar_label.setValue(int(progress_value))
                        self.update_progress_bar_style(int(progress_value))

                        # # Update classification labels
                        self.classify_suhu(float(suhu))
                        self.classify_tds(int(tds))
                        self.classify_ph(float(ph))

                        # Update Google Maps location
                        self.update_google_maps(float(latitude), float(longitude))
                        # Panggil update_google_maps hanya jika lokasi berubah
                        
                        # Set status logging to active
                        self.statusLogging = 1

            except Exception as e:
                print(f"Error membaca file CSV: {e}")
        else:
            print("File CSV tidak ditemukan.")
            
    # Method yang digunakan untuk klasifikasi status suhu.
    def classify_suhu(self, suhu):
        status_text = "--"
        size_status = 100
        bg_color = "rgb(43, 183, 216)"
        
        if suhu < 10:
            status_text = "Dingin"
            bg_color = "rgb(0, 85, 255)"  # Biru gelap untuk "Dingin"
        elif 10 <= suhu < 20:
            status_text = "Sejuk"
            bg_color = "rgb(0, 128, 255)"  # Biru muda untuk "Sejuk"
        elif 20 <= suhu < 30:
            status_text = "Normal"
            bg_color = "rgb(85, 170, 255)"  # Warna biru muda untuk "Normal"
        elif 30 <= suhu < 40:
            status_text = "Hangat"
            bg_color = "rgb(255, 170, 0)"  # Warna oranye untuk "Hangat"
        elif 40 <= suhu < 50:
            status_text = "Panas"
            bg_color = "rgb(255, 85, 0)"  # Warna oranye terang untuk "Panas"
        else:
            status_text = "Sangat Panas"
            size_status = 150
            bg_color = "rgb(255, 0, 0)"  # Warna merah untuk "Sangat Panas"

        # Pengaturan format tulisan status.
        self.ui.suhu_status_label.setText(QCoreApplication.translate("MainWindow", status_text, None))
        self.ui.suhu_status_label.setMinimumSize(QSize(size_status, 35))
        self.ui.suhu_status_label.setStyleSheet(f"""
        QLabel {{
            background-color: {bg_color};  /* Set background color based on condition */
            color: white;  /* Warna teks */
            padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */
            border-radius: 8px;  /* Membuat sudut bulat */
        }}
        """)

    # Method yang digunakan untuk klasifikasi status pH.
    def classify_ph(self, ph):
        status_text = "--"
        size_status = 100
        bg_color = "rgb(43, 183, 216)"
        # Menentukan status dan warna berdasarkan rentang pH    
        if 0 <= ph < 1:
            status_text = "Sangat Asam"
            size_status = 150
            bg_color = "rgb(255, 0, 0)"  # Merah
        elif 1 <= ph < 2:
            status_text = "Sangat Asam"
            size_status = 150
            bg_color = "rgb(255, 50, 0)"  # Merah Oranye
        elif 2 <= ph < 3:
            status_text = "Asam"
            size_status = 100
            bg_color = "rgb(255, 100, 0)"  # Oranye
        elif 3 <= ph < 4:
            status_text = "Asam"
            bg_color = "rgb(255, 150, 0)"  # Kuning Oranye
        elif 4 <= ph < 5:
            status_text = "Asam"
            size_status = 100
            bg_color = "rgb(255, 200, 0)"  # Kuning
        elif 5 <= ph < 6:
            status_text = "Asam"
            size_status = 100
            bg_color = "rgb(255, 255, 0)"  # Kuning Terang
        elif 6 <= ph < 7:
            status_text = "Netral"
            size_status = 100
            bg_color = "rgb(200, 255, 0)"  # Kuning Hijau
        elif 7 <= ph < 8:
            status_text = "Netral"
            size_status = 100
            bg_color = "rgb(0, 255, 0)"  # Hijau
        elif 8 <= ph < 9:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(0, 200, 0)"  # Hijau Tua
        elif 9 <= ph < 10:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(0, 150, 255)"  # Biru Muda
        elif 10 <= ph < 11:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(0, 100, 255)"  # Biru
        elif 11 <= ph < 12:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(0, 50, 255)"  # Biru Tua
        elif 12 <= ph < 13:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(50, 0, 255)"  # Ungu Muda
        elif 13 <= ph < 14:
            status_text = "Basa"
            size_status = 100
            bg_color = "rgb(100, 0, 255)"  # Ungu
        elif ph == 14:
            status_text = "Sangat Basa"
            size_status = 150
            bg_color = "rgb(150, 0, 255)"  # Ungu Tua
            
        # Pengaturan format tulisan status.
        self.ui.ph_status_label.setText(QCoreApplication.translate("MainWindow", status_text, None))
        self.ui.ph_status_label.setMinimumSize(QSize(size_status, 35))
        self.ui.ph_status_label.setStyleSheet(f"""
        QLabel {{
            background-color: {bg_color};  /* Set background color based on condition */
            color: white;  /* Warna teks */
            padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */
            border-radius: 8px;  /* Membuat sudut bulat */
        }}
        """)
        
    # Method yang digunakan untuk klasifikasi status tds.
    def classify_tds(self, tds):
        status_text = "--"
        size_status = 100
        bg_color = "rgb(43, 183, 216)"
    
        if tds < 100:
            status_text = "Sangat Baik"
            size_status = 150
            bg_color = "rgb(43, 183, 216)"  # Warna biru untuk "Sangat Baik"
        elif 100 <= tds < 300:
            status_text = "Baik"
            size_status = 100
            bg_color = "rgb(85, 170, 255)"  # Warna biru muda untuk "Baik"
        elif 300 <= tds < 600:
            status_text = "Cukup Baik"
            size_status = 140
            bg_color = "rgb(255, 195, 0)"  # Warna kuning untuk "Cukup Baik"
        elif 600 <= tds < 800:
            status_text = "Kurang Baik"
            size_status = 150
            bg_color = "rgb(255, 165, 0)"  # Warna oranye muda untuk "Kurang Baik"
        else:  # tds >= 800
            status_text = "Tercemar"
            size_status = 140
            bg_color = "rgb(255, 0, 0)"  # Warna merah untuk "Tercemar"

        # Pengaturan format tulisan status.
        self.ui.tds_status_label.setText(QCoreApplication.translate("MainWindow", status_text, None))
        self.ui.tds_status_label.setMinimumSize(QSize(size_status, 35))
        self.ui.tds_status_label.setStyleSheet(f"""
        QLabel {{
            background-color: {bg_color};  /* Set background color based on condition */
            color: white;  /* Warna teks */
            padding: 5px;  /* Padding untuk memberi jarak antara teks dan border */
            border-radius: 8px;  /* Membuat sudut bulat */
        }}
        """)
    
    def update_progress_bar_style(self, value):
        """Perbarui gaya progress bar berdasarkan nilai."""
        if 0 <= value <= 20:
            chunk_color = "#FF0000"  # Merah
        elif 21 <= value <= 40:
            chunk_color = "#FFA500"  # Oranye
        elif 41 <= value <= 60:
            chunk_color = "#FFFF00"  # Kuning
        elif 61 <= value <= 80:
            chunk_color = "#008000"  # Hijau
        else:  # 81-100
            chunk_color = "#0000FF"  # Biru

        # Perbarui StyleSheet untuk QProgressBar
        self.ui.water_bar_label.setStyleSheet(f"""
        QProgressBar {{
            border: 2px solid #005797;
            border-radius: 8px;
            background-color: #e0e0e0;
            text-align: center;
            padding: 2px;
        }}
        QProgressBar::chunk {{
            background-color: {chunk_color};
            border-radius: 8px;
        }}
        """)

    
    # Method untuk mengirim nomor ke Arduino dan menerima pembacaan.
    def send_current_number_to_arduino(self):
           
        self.check_port()

        if not self.serial_port or not self.serial_port.is_open:
            QMessageBox.critical(self, "Error", "Port Arduino tidak ditemukan atau tidak tersedia.")
            return

        try:
            with self.serial_port as ser:
                time.sleep(2)  # Stabilkan koneksi

                # Ambil dan kirim nomor HP 
                nomor_hp = self.currentNumber
                ser.write(nomor_hp.encode('utf-8'))
                print("Mengirim nomor HP:", nomor_hp)

                # Terima data yang dimulai dengan [DATA]:
                while True:
                    if ser.in_waiting > 0:
                        print("Mencoba")
                        line = ser.readline().decode('utf-8').strip()
                        if line.startswith("[DATA]:"):
                            data = line.split(":", 1)[1]  # Ambil data setelah header
                            print(f"Data diterima: {data}")

                            # Pisahkan data dan simpan ke CSV
                            data_parts = data.split(',')
                            if len(data_parts) == 6:
                                timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
                                latitude, longitude, pH, tds, temperature, waterLevel = data_parts

                                csv_file_path = self.resource_path('database\\sensor_data.csv')
                                file_exists = os.path.exists(csv_file_path)
                                is_empty = os.path.getsize(csv_file_path) == 0 if file_exists else True

                                with open(csv_file_path, mode='a', newline='') as file:
                                    writer = csv.writer(file)
                                    
                                    # Tulis header jika file baru atau kosong
                                    if not file_exists or is_empty:
                                        headers = ['Timestamp', 'Latitude', 'Longitude', 'PH', 'TDS', 'Suhu', 'Water Level']
                                        writer.writerow(headers)

                                    # Menulis data sensor ke file CSV
                                    writer.writerow([timestamp, latitude, longitude, pH, tds, temperature, waterLevel])

                                # Update label dengan data terakhir dari CSV
                                self.update_labels_with_latest_data()
                                break
                            else:
                                print("Data sensor tidak lengkap.")
                                continue
                            # break  # Berhenti setelah mendapatkan satu set data [DATA]:
                    else:
                        time.sleep(0.1)  # Tunggu sebentar sebelum mencoba lagi

        except serial.SerialException as e:
            QMessageBox.critical(self, "Error", f"Error saat mengirim data ke Arduino: {e}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
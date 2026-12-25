## ==> GUI FILE
from main import *

GLOBAL_STATE = 0 

class UIFunctions:

    @staticmethod
    def maximize_restore(self):
        global GLOBAL_STATE
        status = GLOBAL_STATE
        
        # If not Fullscreen
        if status == 0:
            self.showFullScreen()
            GLOBAL_STATE = 1
            self.ui.drop_shadow_layout.setContentsMargins(0, 0, 0, 0)
            # self.ui.verticalLayout_2.setContentsMargins(0, 0, 0, 0)

            # Remove border-radius in fullscreen
            self.ui.drop_shadow_frame.setStyleSheet("border-radius: 0px; background-color: rgb(205, 216, 224);")
            
            self.ui.btn_maximize.setToolTip("Restore")
            
            # Memastikan event diproses
            QApplication.processEvents()

            self.update()

        # Restore to normal size
        else:
            GLOBAL_STATE = 0
            self.showNormal()

            # Restore border-radius when exiting fullscreen
            self.ui.drop_shadow_layout.setContentsMargins(0, 0, 0, 0)
            # self.ui.verticalLayout_2.setContentsMargins(10, 10, 10, 10)

            self.ui.drop_shadow_frame.setStyleSheet("border-radius:0px; background-color: rgb(205, 216, 224);")
            self.ui.btn_maximize.setToolTip("Maximize")

            QApplication.processEvents()  # Pastikan event diproses

            self.update()
            

    # UI Definitions
    @staticmethod
    def uiDefinitions(self):
        # Remove Title Bar
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        # SET DROPSHADOW WINDOW
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(20)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(0)
        self.shadow.setColor(QColor(0, 0, 0, 100))

        # APPLY DROPSHADOW TO FRAME
        self.ui.drop_shadow_frame.setGraphicsEffect(self.shadow)

        # Maximize / Restore
        self.ui.btn_maximize.clicked.connect(lambda: UIFunctions.maximize_restore(self))

        # Minimize
        self.ui.btn_minimize.clicked.connect(lambda: self.showMinimized())

        # Close
        self.ui.btn_close.clicked.connect(lambda: self.close())

    # Return Status if Window is Maximized or Restored
    @staticmethod
    def returnStatus():
        return GLOBAL_STATE

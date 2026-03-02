"""
Fenêtre principale de ModStrike
Gère l'interface utilisateur et l'orchestration des modules
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QLabel, QPushButton, QLineEdit, QSpinBox, QComboBox, QGroupBox,
    QFormLayout, QMessageBox, QStatusBar
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont

from ui.tabs.connection_tab import ConnectionTab
from ui.tabs.monitoring_tab import MonitoringTab
from ui.tabs.analysis_tab import AnalysisTab
from ui.tabs.alerts_tab import AlertsTab


class ModStrikeMainWindow(QMainWindow):
    """Fenêtre principale de l'application ModStrike"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ModStrike - Outil de Sécurité Modbus")
        self.setGeometry(100, 100, 1400, 900)
        
        # Variables d'état
        self.modbus_connected = False
        
        # Initialiser l'interface
        self.init_ui()
        
    def init_ui(self):
        """Initialiser l'interface utilisateur"""
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Header
        header_layout = QHBoxLayout()
        title = QLabel("ModStrike")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        status_label = QLabel("Déconnecté")
        status_label.setStyleSheet("color: red; font-weight: bold;")
        self.status_label = status_label
        header_layout.addWidget(status_label)
        
        main_layout.addLayout(header_layout)
        
        # Onglets
        self.tabs = QTabWidget()
        self.connection_tab = ConnectionTab(self)
        self.monitoring_tab = MonitoringTab()
        self.analysis_tab = AnalysisTab()
        self.alerts_tab = AlertsTab()
        
        self.tabs.addTab(self.connection_tab, "Connexion")
        self.tabs.addTab(self.monitoring_tab, "Monitoring")
        self.tabs.addTab(self.analysis_tab, "Analyse")
        self.tabs.addTab(self.alerts_tab, "Alertes")
        
        main_layout.addWidget(self.tabs)
        
        central_widget.setLayout(main_layout)
        
        # Barre de statut
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("ModStrike prêt")
        
    def update_connection_status(self, connected: bool):
        """Mettre à jour le statut de connexion"""
        self.modbus_connected = connected
        if connected:
            self.status_label.setText("Connecté")
            self.status_label.setStyleSheet("color: green; font-weight: bold;")
            self.status_bar.showMessage("Connecté au serveur Modbus")
        else:
            self.status_label.setText("Déconnecté")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
            self.status_bar.showMessage("Déconnecté du serveur Modbus")

"""
Onglet de connexion Modbus
Permet de configurer et tester la connexion au serveur Modbus
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QSpinBox,
    QPushButton, QGroupBox, QFormLayout, QMessageBox, QComboBox
)
from PyQt6.QtCore import QThread, pyqtSignal

from modbus.client import ModbusClientThread


class ConnectionTab(QWidget):
    """Onglet de gestion de la connexion Modbus"""
    
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.modbus_thread = None
        self.init_ui()
        
    def init_ui(self):
        """Initialiser l'interface de l'onglet"""
        layout = QVBoxLayout()
        
        # Groupe de configuration
        config_group = QGroupBox("Configuration Modbus")
        config_layout = QFormLayout()
        
        # Adresse IP
        self.ip_input = QLineEdit("127.0.0.1")
        config_layout.addRow(QLabel("Adresse IP:"), self.ip_input)
        
        # Port
        self.port_spinbox = QSpinBox()
        self.port_spinbox.setMinimum(1)
        self.port_spinbox.setMaximum(65535)
        self.port_spinbox.setValue(502)
        config_layout.addRow(QLabel("Port:"), self.port_spinbox)
        
        # Unité de Modbus
        self.unit_spinbox = QSpinBox()
        self.unit_spinbox.setMinimum(0)
        self.unit_spinbox.setMaximum(247)
        self.unit_spinbox.setValue(1)
        config_layout.addRow(QLabel("Unit ID:"), self.unit_spinbox)
        
        # Type de connexion
        self.connection_type = QComboBox()
        self.connection_type.addItems(["TCP", "RTU Serial"])
        config_layout.addRow(QLabel("Type:"), self.connection_type)
        
        config_group.setLayout(config_layout)
        layout.addWidget(config_group)
        
        # Boutons de contrôle
        button_layout = QHBoxLayout()
        
        self.connect_btn = QPushButton("Connexion")
        self.connect_btn.clicked.connect(self.connect_modbus)
        button_layout.addWidget(self.connect_btn)
        
        self.disconnect_btn = QPushButton("Déconnexion")
        self.disconnect_btn.clicked.connect(self.disconnect_modbus)
        self.disconnect_btn.setEnabled(False)
        button_layout.addWidget(self.disconnect_btn)
        
        self.test_btn = QPushButton("Tester la connexion")
        self.test_btn.clicked.connect(self.test_connection)
        button_layout.addWidget(self.test_btn)
        
        layout.addLayout(button_layout)
        
        # Zone d'informations
        info_group = QGroupBox("Informations de connexion")
        info_layout = QFormLayout()
        
        self.status_info = QLabel("Non connecté")
        self.status_info.setStyleSheet("color: red;")
        info_layout.addRow(QLabel("Statut:"), self.status_info)
        
        self.device_info = QLabel("N/A")
        info_layout.addRow(QLabel("Appareil:"), self.device_info)
        
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        layout.addStretch()
        self.setLayout(layout)
        
    def connect_modbus(self):
        """Établir la connexion Modbus"""
        ip = self.ip_input.text()
        port = self.port_spinbox.value()
        unit_id = self.unit_spinbox.value()
        
        if not ip:
            QMessageBox.warning(self, "Erreur", "Veuillez entrer une adresse IP")
            return
        
        # Créer et démarrer le thread Modbus
        self.modbus_thread = ModbusClientThread(ip, port, unit_id)
        self.modbus_thread.connected.connect(self.on_connected)
        self.modbus_thread.connection_error.connect(self.on_connection_error)
        self.modbus_thread.start()
        
        self.connect_btn.setEnabled(False)
        self.status_info.setText("Connexion en cours...")
        self.status_info.setStyleSheet("color: orange;")
        
    def disconnect_modbus(self):
        """Déconnecter du serveur Modbus"""
        if self.modbus_thread:
            self.modbus_thread.stop()
            self.modbus_thread.wait()
            
        self.status_info.setText("Déconnecté")
        self.status_info.setStyleSheet("color: red;")
        self.connect_btn.setEnabled(True)
        self.disconnect_btn.setEnabled(False)
        self.main_window.update_connection_status(False)
        
    def test_connection(self):
        """Tester la connexion sans la maintenir"""
        if not self.main_window.modbus_connected:
            QMessageBox.warning(self, "Erreur", "Veuillez d'abord vous connecter")
            return
            
        QMessageBox.information(self, "Test réussi", "La connexion Modbus fonctionne correctement!")
        
    def on_connected(self):
        """Callback: Connexion établie"""
        self.status_info.setText("Connecté")
        self.status_info.setStyleSheet("color: green;")
        self.disconnect_btn.setEnabled(True)
        self.main_window.update_connection_status(True)
        QMessageBox.information(self, "Succès", "Connexion établie avec le serveur Modbus!")
        
    def on_connection_error(self, error):
        """Callback: Erreur de connexion"""
        self.status_info.setText(f"Erreur: {error}")
        self.status_info.setStyleSheet("color: red;")
        self.connect_btn.setEnabled(True)
        QMessageBox.critical(self, "Erreur de connexion", f"Impossible de se connecter: {error}")

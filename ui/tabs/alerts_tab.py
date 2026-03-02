"""
Onglet de gestion des alertes
Affiche et gère les alertes de sécurité en temps réel
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView, QSpinBox,
    QComboBox, QFormLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor


class AlertsTab(QWidget):
    """Onglet de gestion des alertes"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialiser l'interface des alertes"""
        layout = QVBoxLayout()
        
        # Panneau de configuration des alertes
        config_group = QGroupBox("Configuration des Alertes")
        config_layout = QFormLayout()
        
        # Seuil critique
        self.critical_threshold = QSpinBox()
        self.critical_threshold.setMinimum(0)
        self.critical_threshold.setMaximum(1000)
        self.critical_threshold.setValue(100)
        config_layout.addRow(QLabel("Seuil critique:"), self.critical_threshold)
        
        # Seuil d'avertissement
        self.warning_threshold = QSpinBox()
        self.warning_threshold.setMinimum(0)
        self.warning_threshold.setMaximum(1000)
        self.warning_threshold.setValue(50)
        config_layout.addRow(QLabel("Seuil d'avertissement:"), self.warning_threshold)
        
        # Type d'alerte
        self.alert_type = QComboBox()
        self.alert_type.addItems(["Sécurité", "Performance", "Disponibilité"])
        config_layout.addRow(QLabel("Type d'alerte:"), self.alert_type)
        
        config_group.setLayout(config_layout)
        layout.addWidget(config_group)
        
        # Tableau des alertes
        alerts_group = QGroupBox("Alertes Actives")
        alerts_layout = QVBoxLayout()
        
        self.alerts_table = QTableWidget()
        self.alerts_table.setColumnCount(5)
        self.alerts_table.setHorizontalHeaderLabels([
            "Heure", "Sévérité", "Type", "Source", "Message"
        ])
        self.alerts_table.horizontalHeader().setSectionResizeMode(
            4, QHeaderView.ResizeMode.Stretch
        )
        
        alerts_layout.addWidget(self.alerts_table)
        alerts_group.setLayout(alerts_layout)
        layout.addWidget(alerts_group)
        
        # Boutons
        button_layout = QHBoxLayout()
        
        test_btn = QPushButton("Générer une alerte de test")
        test_btn.clicked.connect(self.add_test_alert)
        button_layout.addWidget(test_btn)
        
        clear_btn = QPushButton("Effacer les alertes")
        clear_btn.clicked.connect(self.clear_alerts)
        button_layout.addWidget(clear_btn)
        
        export_btn = QPushButton("Exporter les alertes")
        export_btn.clicked.connect(self.export_alerts)
        button_layout.addWidget(export_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
    def add_test_alert(self):
        """Ajouter une alerte de test"""
        alerts = [
            ("14:32:15", "Critique", "Sécurité", "192.168.1.100", "Tentative d'accès non autorisé"),
            ("14:31:42", "Élevée", "Sécurité", "192.168.1.105", "Commande d'écriture suspecte"),
            ("14:30:10", "Moyenne", "Performance", "Local", "Latence élevée détectée"),
        ]
        
        for time_str, severity, type_alert, source, message in alerts:
            self.add_alert(time_str, severity, type_alert, source, message)
            
    def add_alert(self, time_str, severity, type_alert, source, message):
        """Ajouter une alerte au tableau"""
        row = self.alerts_table.rowCount()
        self.alerts_table.insertRow(row)
        
        # Heure
        self.alerts_table.setItem(row, 0, QTableWidgetItem(time_str))
        
        # Sévérité avec couleur
        severity_item = QTableWidgetItem(severity)
        if severity == "Critique":
            severity_item.setBackground(QColor(255, 100, 100))
        elif severity == "Élevée":
            severity_item.setBackground(QColor(255, 200, 100))
        else:
            severity_item.setBackground(QColor(255, 255, 150))
        self.alerts_table.setItem(row, 1, severity_item)
        
        # Type
        self.alerts_table.setItem(row, 2, QTableWidgetItem(type_alert))
        
        # Source
        self.alerts_table.setItem(row, 3, QTableWidgetItem(source))
        
        # Message
        self.alerts_table.setItem(row, 4, QTableWidgetItem(message))
        
    def clear_alerts(self):
        """Effacer toutes les alertes"""
        self.alerts_table.setRowCount(0)
        
    def export_alerts(self):
        """Exporter les alertes"""
        with open("modstrike_alerts.csv", "w") as f:
            f.write("Heure,Sévérité,Type,Source,Message\n")
            for row in range(self.alerts_table.rowCount()):
                items = []
                for col in range(5):
                    item = self.alerts_table.item(row, col)
                    items.append(item.text() if item else "")
                f.write(",".join(items) + "\n")

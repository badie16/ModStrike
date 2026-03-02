"""
Onglet d'analyse de sécurité Modbus
Affiche les résultats d'analyse et de détection de menaces
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QGroupBox, QTextEdit, QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor


class AnalysisTab(QWidget):
    """Onglet d'analyse de sécurité"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialiser l'interface d'analyse"""
        layout = QVBoxLayout()
        
        # Groupe d'analyse
        analysis_group = QGroupBox("Analyse de Sécurité")
        analysis_layout = QVBoxLayout()
        
        # Tableau des résultats
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(4)
        self.results_table.setHorizontalHeaderLabels([
            "Type", "Sévérité", "Registre", "Description"
        ])
        self.results_table.horizontalHeader().setSectionResizeMode(
            3, QHeaderView.ResizeMode.Stretch
        )
        
        analysis_layout.addWidget(QLabel("Détections:"))
        analysis_layout.addWidget(self.results_table)
        
        analysis_group.setLayout(analysis_layout)
        layout.addWidget(analysis_group)
        
        # Groupe de rapport
        report_group = QGroupBox("Rapport d'Analyse")
        report_layout = QVBoxLayout()
        
        self.report_text = QTextEdit()
        self.report_text.setReadOnly(True)
        self.report_text.setPlaceholderText("Le rapport d'analyse s'affichera ici...")
        
        report_layout.addWidget(self.report_text)
        report_group.setLayout(report_layout)
        layout.addWidget(report_group)
        
        # Boutons
        button_layout = QHBoxLayout()
        
        scan_btn = QPushButton("Démarrer l'analyse")
        scan_btn.clicked.connect(self.start_analysis)
        button_layout.addWidget(scan_btn)
        
        export_btn = QPushButton("Exporter le rapport")
        export_btn.clicked.connect(self.export_report)
        button_layout.addWidget(export_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
    def start_analysis(self):
        """Démarrer l'analyse de sécurité"""
        # Effacer les résultats précédents
        self.results_table.setRowCount(0)
        self.report_text.clear()
        
        # Ajouter des résultats d'exemple
        self.add_result("Accès Non Authentifié", "Critique", "0-100", 
                       "Le serveur n'a pas de mécanisme d'authentification")
        self.add_result("Commandes Non Validées", "Élevée", "50-150",
                       "Les commandes d'écriture ne sont pas validées")
        self.add_result("Pas de Chiffrement", "Élevée", "N/A",
                       "La communication n'est pas chiffrée")
        
        # Rapport
        report = """
=== RAPPORT D'ANALYSE DE SÉCURITÉ MODBUS ===

Date: 2024-01-15
Serveur: 127.0.0.1:502

RÉSUMÉ:
- Menaces critiques détectées: 1
- Menaces élevées détectées: 2
- Menaces moyennes détectées: 0

RECOMMANDATIONS:
1. Implémenter l'authentification
2. Valider toutes les commandes d'écriture
3. Chiffrer la communication (TLS)
4. Implémenter la journalisation des accès
5. Restreindre l'accès par IP

=== FIN DU RAPPORT ===
        """
        self.report_text.setText(report)
        
    def add_result(self, type_threat, severity, register, description):
        """Ajouter un résultat au tableau"""
        row = self.results_table.rowCount()
        self.results_table.insertRow(row)
        
        # Type
        item = QTableWidgetItem(type_threat)
        self.results_table.setItem(row, 0, item)
        
        # Sévérité avec couleur
        severity_item = QTableWidgetItem(severity)
        if severity == "Critique":
            severity_item.setBackground(QColor(255, 100, 100))
        elif severity == "Élevée":
            severity_item.setBackground(QColor(255, 200, 100))
        else:
            severity_item.setBackground(QColor(200, 255, 100))
        self.results_table.setItem(row, 1, severity_item)
        
        # Registre
        self.results_table.setItem(row, 2, QTableWidgetItem(register))
        
        # Description
        self.results_table.setItem(row, 3, QTableWidgetItem(description))
        
    def export_report(self):
        """Exporter le rapport"""
        report_content = self.report_text.toPlainText()
        if report_content:
            with open("modstrike_report.txt", "w") as f:
                f.write(report_content)

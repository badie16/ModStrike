"""
Onglet de monitoring en temps réel
Affiche les données Modbus avec graphiques PyQtGraph
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSpinBox,
    QPushButton, QGroupBox, QFormLayout
)
from PyQt6.QtCore import Qt
import pyqtgraph as pg
import numpy as np


class MonitoringTab(QWidget):
    """Onglet de monitoring avec graphiques en temps réel"""
    
    def __init__(self):
        super().__init__()
        self.data_points = 100
        self.init_ui()
        
    def init_ui(self):
        """Initialiser l'interface de monitoring"""
        layout = QHBoxLayout()
        
        # Panneau de contrôle gauche
        control_panel = QVBoxLayout()
        
        control_group = QGroupBox("Paramètres")
        control_layout = QFormLayout()
        
        # Registre de départ
        self.start_register = QSpinBox()
        self.start_register.setMinimum(0)
        self.start_register.setMaximum(9999)
        self.start_register.setValue(0)
        control_layout.addRow(QLabel("Registre de départ:"), self.start_register)
        
        # Nombre de registres
        self.num_registers = QSpinBox()
        self.num_registers.setMinimum(1)
        self.num_registers.setMaximum(100)
        self.num_registers.setValue(10)
        control_layout.addRow(QLabel("Nombre de registres:"), self.num_registers)
        
        # Intervalle de lecture (ms)
        self.poll_interval = QSpinBox()
        self.poll_interval.setMinimum(100)
        self.poll_interval.setMaximum(10000)
        self.poll_interval.setValue(500)
        control_layout.addRow(QLabel("Intervalle (ms):"), self.poll_interval)
        
        control_group.setLayout(control_layout)
        control_panel.addWidget(control_group)
        
        # Boutons
        button_layout = QVBoxLayout()
        
        self.start_btn = QPushButton("Démarrer le monitoring")
        self.start_btn.clicked.connect(self.start_monitoring)
        button_layout.addWidget(self.start_btn)
        
        self.stop_btn = QPushButton("Arrêter le monitoring")
        self.stop_btn.setEnabled(False)
        self.stop_btn.clicked.connect(self.stop_monitoring)
        button_layout.addWidget(self.stop_btn)
        
        control_panel.addLayout(button_layout)
        control_panel.addStretch()
        
        layout.addLayout(control_panel, 0)
        
        # Graphiques
        graph_layout = QVBoxLayout()
        
        # Créer les graphiques PyQtGraph
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setTitle("Données Modbus en temps réel")
        self.plot_widget.setLabel('left', 'Valeur')
        self.plot_widget.setLabel('bottom', 'Temps')
        self.plot_widget.addLegend()
        
        # Courbe de données
        self.curve = self.plot_widget.plot(pen='b', name='Registre 0')
        
        # Générer des données de test
        self.x_data = np.arange(0, self.data_points)
        self.y_data = np.sin(np.linspace(0, 4*np.pi, self.data_points)) * 100
        
        graph_layout.addWidget(self.plot_widget)
        layout.addLayout(graph_layout, 1)
        
        self.setLayout(layout)
        
    def start_monitoring(self):
        """Démarrer le monitoring"""
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.curve.setData(self.x_data, self.y_data)
        
    def stop_monitoring(self):
        """Arrêter le monitoring"""
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.curve.clear()


# Import numpy pour les données de test
import numpy as np

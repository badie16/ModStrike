"""
Module de visualisation des données Modbus
Utilise PyQtGraph pour des graphiques haute performance
"""

import pyqtgraph as pg
import numpy as np
from PyQt6.QtWidgets import QWidget, QVBoxLayout
from PyQt6.QtCore import Qt


class RealTimePlotter:
    """Ploteur de données en temps réel avec PyQtGraph"""
    
    def __init__(self, title="Données Modbus", max_points=100):
        self.title = title
        self.max_points = max_points
        self.data = {}
        self.plot_widget = None
        self.curves = {}
        
    def create_plot(self, labels):
        """Créer un graphique pour les étiquettes données"""
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setTitle(self.title)
        self.plot_widget.setLabel('left', 'Valeur')
        self.plot_widget.setLabel('bottom', 'Temps (échantillons)')
        self.plot_widget.addLegend()
        
        colors = ['#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']
        
        for i, label in enumerate(labels):
            color = colors[i % len(colors)]
            self.curves[label] = self.plot_widget.plot(
                pen=color,
                name=label,
                symbol='o',
                symbolSize=5
            )
            self.data[label] = np.array([])
            
        return self.plot_widget
        
    def update_data(self, label, value):
        """Mettre à jour les données d'une série"""
        if label in self.data:
            self.data[label] = np.append(self.data[label], value)
            
            # Garder seulement les N derniers points
            if len(self.data[label]) > self.max_points:
                self.data[label] = self.data[label][-self.max_points:]
                
            # Mettre à jour la courbe
            x_data = np.arange(len(self.data[label]))
            self.curves[label].setData(x_data, self.data[label])
            
    def clear(self):
        """Effacer tous les données"""
        for label in self.data:
            self.data[label] = np.array([])
            self.curves[label].clear()


class HistogramPlotter:
    """Ploteur d'histogrammes pour PyQtGraph"""
    
    def __init__(self, title="Histogramme"):
        self.title = title
        self.plot_widget = None
        
    def create_plot(self):
        """Créer un histogramme"""
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setTitle(self.title)
        return self.plot_widget
        
    def plot_data(self, x_data, y_data, name="Données"):
        """Tracer les données"""
        self.plot_widget.plot(
            x_data, y_data,
            pen='b',
            symbol='o',
            symbolSize=8,
            name=name
        )

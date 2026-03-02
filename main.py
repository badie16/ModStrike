#!/usr/bin/env python3
"""
ModStrike - Outil graphique de sécurité Modbus
Application de bureau PyQt6 pour l'analyse et la sécurité Modbus
"""

import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import ModStrikeMainWindow


def main():
    app = QApplication(sys.argv)
    
    # Configuration de l'application
    app.setApplicationName("ModStrike")
    app.setApplicationVersion("1.0.0")
    
    # Créer et afficher la fenêtre principale
    window = ModStrikeMainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()

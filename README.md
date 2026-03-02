# ModStrike - Outil de Sécurité Modbus

ModStrike est une application de bureau PyQt6 pour l'analyse, le monitoring et la sécurité des protocoles Modbus TCP/RTU.

## Caractéristiques

- **Connexion Modbus**: Support TCP et RTU Serial
- **Monitoring en temps réel**: Visualisation des données Modbus avec PyQtGraph
- **Analyse de sécurité**: Détection des vulnérabilités et menaces
- **Système d'alertes**: Alertes configurables pour les événements de sécurité
- **Exportation de rapports**: Export en CSV et TXT

## Installation

### Prérequis
- Python 3.8+
- pip ou pip3

### Étapes d'installation

1. **Cloner ou télécharger le projet**
```bash
git clone <url-du-repo>
cd modstrike
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Lancer l'application**
```bash
python main.py
```

## Structure du projet

```
modstrike/
├── main.py                 # Point d'entrée de l'application
├── requirements.txt        # Dépendances Python
├── ui/                     # Interface utilisateur
│   ├── main_window.py      # Fenêtre principale
│   └── tabs/               # Onglets de l'interface
│       ├── connection_tab.py       # Gestion de la connexion
│       ├── monitoring_tab.py       # Monitoring en temps réel
│       ├── analysis_tab.py         # Analyse de sécurité
│       └── alerts_tab.py           # Gestion des alertes
├── modbus/                 # Module Modbus
│   └── client.py          # Client Modbus asynchrone
└── graphs/                 # Module de visualisation
    └── plotter.py         # Ploteurs PyQtGraph
```

## Utilisation

### 1. Connexion à un serveur Modbus

1. Ouvrir l'onglet **"Connexion"**
2. Entrer l'adresse IP et le port du serveur Modbus
3. Cliquer sur **"Connexion"**
4. Utiliser **"Tester la connexion"** pour valider

### 2. Monitoring en temps réel

1. Accéder à l'onglet **"Monitoring"**
2. Configurer le registre de départ et le nombre de registres
3. Cliquer sur **"Démarrer le monitoring"**
4. Les données s'affichent en graphique en temps réel

### 3. Analyse de sécurité

1. Aller à l'onglet **"Analyse"**
2. Cliquer sur **"Démarrer l'analyse"**
3. Consulter les menaces détectées et le rapport
4. **"Exporter le rapport"** pour sauvegarder les résultats

### 4. Gestion des alertes

1. Accéder à l'onglet **"Alertes"**
2. Configurer les seuils d'alerte
3. **"Générer une alerte de test"** pour vérifier le système
4. Exporter les alertes pour traçabilité

## Configuration avancée

### Modifier les seuils d'alerte

Dans `ui/tabs/alerts_tab.py`:
```python
self.critical_threshold.setValue(100)  # Seuil critique
self.warning_threshold.setValue(50)    # Seuil d'avertissement
```

### Ajouter des registres à monitorer

Dans `modbus/client.py`:
```python
result = self.client.read_holding_registers(
    address=0,      # Adresse de départ
    count=20,       # Nombre de registres (modifier ici)
    slave=self.unit_id
)
```

### Personnaliser les graphiques

Utiliser les fonctions dans `graphs/plotter.py`:
```python
plotter = RealTimePlotter(title="Mes données", max_points=200)
```

## Dépendances

- **PyQt6**: Interface graphique
- **pymodbus**: Communication Modbus TCP/RTU
- **PyQtGraph**: Graphiques haute performance
- **numpy**: Traitement des données
- **pyserial**: Communication série (pour RTU)

## Sécurité

⚠️ **Important**: Cette application est conçue pour l'analyse et le testing. 
Utilisez-la uniquement sur des systèmes autorisés et avec les permissions appropriées.

## Améliorations futures

- [ ] Support Modbus RTU Serial
- [ ] Authentification Modbus
- [ ] Chiffrement TLS
- [ ] Détection d'anomalies avec ML
- [ ] Dashboard web
- [ ] Enregistrement des données en base de données

## Support

Pour les questions ou les bugs, veuillez ouvrir une issue sur le dépôt GitHub.

## Licence

MIT License - Voir LICENSE pour plus de détails.

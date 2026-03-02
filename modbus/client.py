"""
Client Modbus asynchrone pour PyQt6
Utilise pymodbus pour la communication TCP/RTU
"""

from PyQt6.QtCore import QThread, pyqtSignal
from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ModbusException


class ModbusClientThread(QThread):
    """Thread de communication Modbus"""
    
    # Signaux
    connected = pyqtSignal()
    disconnected = pyqtSignal()
    connection_error = pyqtSignal(str)
    data_received = pyqtSignal(dict)
    
    def __init__(self, host, port, unit_id):
        super().__init__()
        self.host = host
        self.port = port
        self.unit_id = unit_id
        self.running = False
        self.client = None
        
    def run(self):
        """Exécuter la connexion Modbus"""
        try:
            # Créer le client Modbus TCP
            self.client = ModbusTcpClient(
                host=self.host,
                port=self.port,
                timeout=5
            )
            
            # Tenter la connexion
            if self.client.connect():
                self.running = True
                self.connected.emit()
                
                # Boucle de communication
                while self.running:
                    # Lire les registres de holding (exemple: registres 0-10)
                    result = self.client.read_holding_registers(
                        address=0,
                        count=10,
                        slave=self.unit_id
                    )
                    
                    if result.isError():
                        self.connection_error.emit("Erreur de lecture des registres")
                        break
                    else:
                        # Émettre les données
                        data = {f"register_{i}": result.registers[i] 
                               for i in range(len(result.registers))}
                        self.data_received.emit(data)
                    
                    # Pause avant la prochaine lecture
                    self.msleep(500)
                    
            else:
                self.connection_error.emit(
                    f"Impossible de se connecter à {self.host}:{self.port}"
                )
                
        except Exception as e:
            self.connection_error.emit(f"Erreur: {str(e)}")
            
        finally:
            if self.client:
                self.client.close()
            self.disconnected.emit()
            
    def stop(self):
        """Arrêter le thread"""
        self.running = False
        
    def write_register(self, address, value):
        """Écrire un registre Modbus"""
        if self.client and self.client.is_socket_open():
            try:
                self.client.write_register(
                    address=address,
                    value=value,
                    slave=self.unit_id
                )
            except Exception as e:
                self.connection_error.emit(f"Erreur d'écriture: {str(e)}")

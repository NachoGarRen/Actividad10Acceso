import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Cargamos las variables del .env
load_dotenv()

class MongoDAO:
    _instance = None  # Aquí guardaremos la instancia única (Singleton)

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDAO, cls).__new__(cls)
            try:
                # Sacamos la URI y el nombre de la DB del .env
                uri = os.getenv("MONGODB_URI")
                db_name = os.getenv("DATABASE_NAME", "hand_tracking_db")
                
                # Conectamos a Atlas
                cls._instance.client = MongoClient(uri)
                cls._instance.db = cls._instance.client[db_name]
                print(f"✅ Conexión exitosa a MongoDB: {db_name}")
            except Exception as e:
                print(f"❌ Error al conectar a MongoDB: {e}")
                cls._instance.db = None
        return cls._instance

    def insert_session(self, session_data):
        """Guarda los datos de una sesión (inicio, fin, duración)"""
        if self.db is not None:
            return self.db.sessions.insert_one(session_data)

    def insert_volume_event(self, event_data):
        """Guarda cada cambio de volumen detectado"""
        if self.db is not None:
            return self.db.volume_events.insert_one(event_data)
    
    def check_connection(self):
        """Devuelve True si la DB está operativa (para el indicador visual OK/--)"""
        try:
            self.client.admin.command('ping')
            return True
        except:
            return False
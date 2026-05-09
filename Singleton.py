class DatabaseConnector:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnector, cls).__new__(cls)
            # Simulación de conexión única
            cls._instance.connection_id = "CONN_88291"
        return cls._instance

# Ambas variables apuntarán al mismo objeto en memoria
db1 = DatabaseConnector()
db2 = DatabaseConnector()
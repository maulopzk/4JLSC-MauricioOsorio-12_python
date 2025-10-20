import mysql.connector
from mysql.connector import Error

class ConexionBD:
    def __init__(self, host, port, user, password, database):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database

    def conectar(self):
        try:
            conexion = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if conexion.is_connected():
                print("Conexión exitosa a la base de datos.")
            return conexion
        except Error as e:
            print("Error al conectar:", e)
            return None
from conexion import ConexionBD
from validaciones import Registro
import mysql.connector

class RegistroBD:
        
    def __init__(self,host,port,user,password,database):
        #se le pasan los parametros a la base de datos
        self.conexion_obj = ConexionBD(host,port,user,password,database) 



    def insertar(self, reg: Registro):
        sql = """INSERT INTO informacion (Nombre, Apellidos, Telefono, Estatura, Edad, Genero, id_paciente)
                VALUES (%s, %s, %s, %s, %s, %s, %s);"""
        
        conexion = None
        cursor = None

        try:
            valores = (reg.nombre, reg.apellidos, reg.telefono, reg.estatura, reg.edad, reg.genero, reg.id_paciente)
            conexion = self.conexion_obj.conectar()
            if not conexion:
                print("No se pudo establecer la conexión.")
                return

            # creamos el cursor
            cursor = conexion.cursor()

            #ejecutar la consulta con el string sql y la tupla
            cursor.execute(sql, valores)
            conexion.commit()
            print("Registro insertado correctamente.")

        except mysql.connector.Error as e:
            print("Error al insertar:", e)

        finally:
            if cursor:
                try:
                    cursor.close()
                except:
                    pass
            if conexion:
                try:
                    conexion.close()
                except:
                    pass
                    
                
             
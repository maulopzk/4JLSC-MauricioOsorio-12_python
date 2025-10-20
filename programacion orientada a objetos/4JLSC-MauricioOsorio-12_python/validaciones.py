import re
class Registro:
    def __init__(self,nombre,apellidos,telefono,estatura,edad,genero,id_paciente):
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.estatura = estatura
        self.edad = edad
        self.genero = genero
        self.id_paciente = id_paciente

class Validaciones:

    #se crea una expresion regular
    _regex_texto = re.compile(r"^[a-zA-ZÁÉÍÓÚáéíóúñÑ\s]+$")

    def entero_valido(self,valor:str)-> bool:
        try:
            int(valor)
            return True
        except ValueError:
            return False
        
    def decimal_valido(self,valor:str):
        try:
            float(valor)
            return True
        except ValueError:
            return False

    def telefono_valido(self,valor:str) -> bool:
        return valor.isdigit() and len(valor) == 10
    
    def texto_valido(self,valor:str) -> bool:
        return bool(self._regex_texto.match(valor or ""))
    
    


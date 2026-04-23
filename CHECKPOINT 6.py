enunciado = """
Cree una clase de Python llamada Usuario que use el método init y cree un nombre de usuario y una contraseña. Crea un objeto usando la clase.
"""
print(enunciado)

class Usuario:
    def __init__(self, nombre_de_usuario, contraseña):
        self.nombre_de_usuario = nombre_de_usuario
        self.contraseña = contraseña
    def __str__(self):
        return f"Nombre: {self.nombre_de_usuario}, Contraseña: {self.contraseña}"
        
usuario1 = Usuario("Jon",123456789)

print(str(usuario1))
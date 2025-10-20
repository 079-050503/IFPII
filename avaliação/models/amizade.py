from datetime import date
from models.usuario import Usuario

class Amizade:
    def __init__(self, id: int, data_hora: date, usuario1_id: Usuario, usuario2_id: Usuario):
        self.id = id
        self.data_hora = data_hora
        self.usuario1_id = usuario1_id
        self.usuario2_id = usuario2_id


    def __repr__(self):
        return f"Amizade(id={self.id}, usuario1_id={self.usuario1_id}, usuario2_id={self.usuario2_id}, data_hora={self.data_hora})"
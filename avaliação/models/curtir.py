from models.usuario import Usuario
from models.post import Post
from datetime import datetime

class Curtir:
    def __init__(self, id: int, data_hora: datetime, usuario_id: int, post_id: int):
        self.id = id
        self.data_hora = data_hora
        self.usuario_id = usuario_id
        self.post_id = post_id


    def __repr__(self):
        return f"Curtida(id={self.id}, data_hora={self.data_hora}, usuario_id={self.usuario_id}, post_id={self.post_id})"

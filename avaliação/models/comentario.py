from datetime import datetime
from usuario import Usuario
from post import Post

class Comentario:
    def __init__(self, id: int, data_hora: datetime, conteudo: str, usuario_id: int, post_id: int):
        self.id = id
        self.data_hora = data_hora
        self.conteudo = conteudo
        self.usuario_id = usuario_id
        self.post_id = post_id

    def __repr__(self):
        return f"Comentario(id={self.id}, data_hora = {self.data_hora}, conteudo='{self.conteudo[:20]}..., post_id={self.post_id}, usuario_id={self.usuario_id}')"
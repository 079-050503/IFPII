from datetime import datetime
from usuario import Usuario

class Post:
    def __init__(self, id: int, data_hora: datetime, conteudo: str, midia: str, usuario: Usuario):
        self.id = id
        self.conteudo = conteudo
        self.midia = midia 
        self.data_hora = data_hora
        self.usuario = usuario


    
    def __repr__(self):
        return f"Post(id={self.id}, usuario={self.usuario}, conteudo='{self.conteudo[:20]}...', data_hora={self.data_hora})"
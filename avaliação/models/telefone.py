from usuario import Usuario

class Telefone:
    def __init__(self, id: int, numero: int, usuario: Usuario):
        self.id = id
        self.numero = numero
        self.usuario = usuario


    def __repr__(self):
        return f'Telefone(id={self.id}, numero={self.numero}, usuario_id={self.usuario})'

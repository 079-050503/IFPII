from datetime import date
from models.telefone import Telefone

class Usuario:
    def __init__(self, id: int, nome_completo: str, email: str, data_nascimento: date, telefones=None):
        self.id = id
        self.nome_completo = nome_completo
        self.email = email
        self.data_nascimento = data_nascimento
        self.telefones = telefones if telefones else []

    @property
    def idade(self):
        if not self.data_nascimento:
            return None
        hoje = date.today()
        anos = hoje.year - self.data_nascimento.year
        if (hoje.month, hoje.day) < (self.data_nascimento.month, self.data_nascimento.day):
            anos -= 1
        return anos

    def imprimir_telefones(self):
        if not self.telefones:
            print("Nenhum telefone cadastrado.")
        for telefone in self.telefones:
            print(telefone)

    def __repr__(self):
        return (f'Usuario(id={self.id}, nome_completo={self.nome_completo}, '
                f'email={self.email}, data_nascimento={self.data_nascimento}, '
                f'idade={self.idade}, telefones={self.telefones})')

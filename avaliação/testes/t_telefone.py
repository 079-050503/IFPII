from models.telefone import Telefone
from dao.telefonedao import TelefoneDAO


telefone1 = Telefone(1, 11999990001, 1)  # usuário 1
telefone2 = Telefone(2, 11999990002, 2)  # usuário 2

TelefoneDAO.create(telefone1)
TelefoneDAO.create(telefone2)


telefones_usuario1 = TelefoneDAO.listar_por_usuario(1)
print("Telefones do usuário 1:", telefones_usuario1)


TelefoneDAO.excluir(2)



print("Telefones do usuário 1 após exclusão:", TelefoneDAO.listar_por_usuario(1))
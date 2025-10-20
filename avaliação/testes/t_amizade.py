from datetime import date
from models.amizade import Amizade
from dao.amizadedao import AmizadeDAO


amizade1 = Amizade(1, date.today(), 1, 2)
AmizadeDAO.create(amizade1)



amizades_usuario1 = AmizadeDAO.listar_por_usuario(1)
print("Amizades do usuário 1:", amizades_usuario1)


AmizadeDAO.excluir(1)


amizades_usuario1_atual = AmizadeDAO.listar_por_usuario(1)
print("Amizades do usuário 1 após exclusão:", amizades_usuario1_atual)
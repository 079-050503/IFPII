from datetime import date
from models.usuario import Usuario
from dao.usuariodao import UsuarioDAO


usuario1 = Usuario(1, "Alice Silva", "alice@email.com", date(1995, 5, 20))
usuario2 = Usuario(2, "Bruno Souza", "bruno@email.com", date(1990, 8, 15))


UsuarioDAO.create(usuario1)
UsuarioDAO.create(usuario2)


usuarios = UsuarioDAO.read()
print("Usuários cadastrados:", usuarios)


usuario = UsuarioDAO.buscar_por_id(1)
print("Usuário com ID 1:", usuario)


usuario1.nome_completo = "Alice S."
UsuarioDAO.atualizar(usuario1)


UsuarioDAO.excluir(2)


usuarios_atualizados = UsuarioDAO.read()
print("Usuários após exclusão:", usuarios_atualizados)

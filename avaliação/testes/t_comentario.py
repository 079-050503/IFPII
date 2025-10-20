from datetime import datetime
from models.comentario import Comentario
from dao.comentariodao import ComentarioDAO

comentario1 = Comentario(1, datetime.now(), "Que legal!", 1, 2)
comentario2 = Comentario(2, datetime.now(), "Obrigado!", 2, 1)


ComentarioDAO.create(comentario1)
ComentarioDAO.create(comentario2)



comentarios_post2 = ComentarioDAO.listar_por_post(2)
print("Comentários do post 2:", comentarios_post2)

ComentarioDAO.excluir(2) 


comentarios_post2_atual = ComentarioDAO.listar_por_post(2)
print("Comentários do post 2 após exclusão:", comentarios_post2_atual)
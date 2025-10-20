from datetime import datetime
from models.post import Post
from dao.postdao import PostDAO

post1 = Post(1, datetime.now(), "Meu primeiro post", "foto1.jpg", 1)
post2 = Post(2, datetime.now(), "Curtindo Python!", None, 2)

PostDAO.create(post1)
PostDAO.create(post2)


posts_usuario1 = PostDAO.listar_por_usuario(1)
print("Posts do usuário 1:", posts_usuario1)


PostDAO.excluir(2)


print("Posts do usuário 1 após exclusão:", PostDAO.listar_por_usuario(1))
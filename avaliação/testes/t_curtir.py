from datetime import datetime
from models.curtir import Curtir
from dao.curtirdao import CurtirDAO

curtida1 = Curtir(1, datetime.now(), 1, 2)
curtida2 = Curtir(2, datetime.now(), 2, 1)

CurtirDAO.create(curtida1)
CurtirDAO.create(curtida2)

curtidas_post1 = CurtirDAO.listar_por_post(1)
print("Curtidas do post 1:", curtidas_post1)

CurtirDAO.excluir(2)


print("Curtidas do post 1 após exclusão:", CurtirDAO.listar_por_post(1))
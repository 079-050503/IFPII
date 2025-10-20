from conexao.conexao import conectar
from models.curtir import Curtir

class CurtirDAO:

    @staticmethod
    def create(curtida: Curtir):

        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO curtidas (id, usuario_id_fk, post_id_fk) 
                 VALUES (%s, %s, %s, %s)'''
        valores = (curtida.id, curtida.data_hora, curtida.usuario_id, curtida.post_id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def listar_por_post(post_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_curtida, data_hora, usuario_id, post_id 
                 FROM curtidas WHERE post_id = %s ORDER BY data_hora DESC'''
        cursor.execute(sql, (post_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Curtir(*linha) for linha in dados]

    @staticmethod
    def listar_por_usuario(usuario_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_curtida, data_hora, usuario_id, post_id 
                 FROM curtidas WHERE usuario_id = %s ORDER BY data_hora DESC'''
        cursor.execute(sql, (usuario_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Curtir(*linha) for linha in dados]

    @staticmethod
    def excluir(curtida_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM curtidas WHERE id_curtida = %s"
        cursor.execute(sql, (curtida_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Curtida com ID {curtida_id} excluída com sucesso!")

from conexao.conexao import conectar
from models.comentario import Comentario

class ComentarioDAO:

    @staticmethod
    def create(comentario: Comentario):

        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO comentarios (id_comentario, data_hora, conteudo, id_usuario_fk, id_post_fk) 
                 VALUES (%s, %s, %s, %s, %s)'''
        valores = (comentario.id, comentario.data_hora, comentario.conteudo, comentario.usuario_id, comentario.post_id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def listar_por_post(post_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_comentario, data_hora, conteudo, id_usuario_fk, id_post_fk 
                 FROM comentarios WHERE id_post_fk = %s ORDER BY data_hora ASC'''
        cursor.execute(sql, (post_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Comentario(*linha) for linha in dados]

    @staticmethod
    def listar_por_usuario(usuario_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_comentario, data_hora, conteudo, id_usuario_fk, id_post_fk 
                 FROM comentarios WHERE id_usuario_fk = %s ORDER BY data_hora ASC'''
        cursor.execute(sql, (usuario_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Comentario(*linha) for linha in dados]

    @staticmethod
    def atualizar(comentario: Comentario):
        con = conectar()
        cursor = con.cursor()
        sql = '''UPDATE comentarios 
                 SET conteudo = %s, data_hora = %s 
                 WHERE id_comentario = %s'''
        valores = (comentario.conteudo, comentario.data_hora, comentario.id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()
        print(f"Comentário com ID {comentario.id} atualizado com sucesso!")

    @staticmethod
    def excluir(comentario_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM comentarios WHERE id_comentario = %s"
        cursor.execute(sql, (comentario_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Comentário com ID {comentario_id} excluído com sucesso!")

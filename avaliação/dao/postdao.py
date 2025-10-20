from conexao.conexao import conectar
from models.post import Post

class PostDAO:

    @staticmethod
    def create(post: Post):
        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO posts (id_post, data_hora, conteudo, midia, id_usuario_fk) 
                 VALUES (%s, %s, %s, %s, %s)'''
        valores = (post.id, post.data_hora, post.conteudo, post.midia, post.usuario_id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def listar_por_usuario(usuario_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_post, data_hora, conteudo, midia, id_usuario_fk 
                 FROM posts WHERE id_usuario_fk = %s ORDER BY data_hora DESC'''
        cursor.execute(sql, (usuario_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Post(*linha) for linha in dados]

    @staticmethod
    def atualizar(post: Post):
        con = conectar()
        cursor = con.cursor()
        sql = '''UPDATE posts 
                 SET conteudo = %s, midia = %s, data_hora = %s 
                 WHERE id_post = %s'''
        valores = (post.conteudo, post.midia, post.data_hora, post.id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()
        print(f"Post com ID {post.id} atualizado com sucesso!")

    @staticmethod
    def excluir(post_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM posts WHERE id_post = %s"
        cursor.execute(sql, (post_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Post com ID {post_id} excluído com sucesso!")

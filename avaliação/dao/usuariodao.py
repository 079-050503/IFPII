from conexao.conexao import conectar
from models.usuario import Usuario
from dao.telefonedao import TelefoneDAO

class UsuarioDAO:

    @staticmethod
    def create(usuario: Usuario):
        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO usuarios (id_usuario, nome_completo, email, data_nascimento) 
                 VALUES (%s, %s, %s, %s)'''
        valores = (usuario.id, usuario.nome_completo, usuario.email, usuario.data_nascimento)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def read():
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_usuario, nome_completo, email, data_nascimento FROM usuarios'''
        cursor.execute(sql)
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Usuario(*linha) for linha in dados]

    @staticmethod
    def buscar_por_id(user_id):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_usuario, nome_completo, email, data_nascimento 
                 FROM usuarios WHERE id_usuario = %s'''
        cursor.execute(sql, (user_id,))
        dado = cursor.fetchone()
        cursor.close()
        con.close()

        if not dado:
            return None

        usuario = Usuario(*dado)
        usuario.telefones = TelefoneDAO.listar_por_usuario(usuario.id)
        return usuario

    @staticmethod
    def atualizar(usuario: Usuario):
        con = conectar()
        cursor = con.cursor()
        sql = '''UPDATE usuarios 
                 SET nome_completo = %s, email = %s, data_nascimento = %s 
                 WHERE id_usuario = %s'''
        valores = (usuario.nome_completo, usuario.email, usuario.data_nascimento, usuario.id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()
        print(f"Usuário '{usuario.nome_completo}' atualizado com sucesso!")

    @staticmethod
    def excluir(user_id):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM usuarios WHERE id_usuario = %s"
        cursor.execute(sql, (user_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Usuário com ID {user_id} excluído com sucesso!")

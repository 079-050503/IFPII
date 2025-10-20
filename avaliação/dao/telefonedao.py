from conexao.conexao import conectar
from models.telefone import Telefone

class TelefoneDAO:

    @staticmethod
    def create(telefone: Telefone):
        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO telefones (id_telefone, numero, id_usuario_fk) 
                 VALUES (%s, %s, %s)'''
        valores = (telefone.id, telefone.numero, telefone.usuario_id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def listar_por_usuario(usuario_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_telefone, numero, id_usuario_fk 
                 FROM telefones WHERE id_usuario_fk = %s'''
        cursor.execute(sql, (usuario_id,))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Telefone(*linha) for linha in dados]

    @staticmethod
    def atualizar(telefone: Telefone):
        con = conectar()
        cursor = con.cursor()
        sql = '''UPDATE telefones SET numero = %s, id_usuario_fk = %s WHERE id_telefone = %s'''
        valores = (telefone.numero, telefone.usuario_id, telefone.id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()
        print(f"Telefone com ID {telefone.id} atualizado com sucesso!")

    @staticmethod
    def excluir(telefone_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM telefones WHERE id_telefone = %s"
        cursor.execute(sql, (telefone_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Telefone com ID {telefone_id} excluído com sucesso!")

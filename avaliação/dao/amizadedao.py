from conexao.conexao import conectar
from models.amizade import Amizade

class AmizadeDAO:

    @staticmethod
    def create(amizade: Amizade):

        con = conectar()
        cursor = con.cursor()
        sql = '''INSERT INTO amizades (id_amizade, data_amizade, usuario1_id_fk, usuario2_id_fk) 
                 VALUES (%s, %s, %s, %s)'''
        valores = (amizade.id, amizade.data_hora, amizade.usuario1_id, amizade.usuario2_id)
        cursor.execute(sql, valores)
        con.commit()
        cursor.close()
        con.close()

    @staticmethod
    def listar_por_usuario(usuario_id: int):
        """Retorna todas as amizades de um usuário"""
        con = conectar()
        cursor = con.cursor()
        sql = '''SELECT id_amizade, data_hora, usuario1_id, usuario2_id 
                 FROM amizades 
                 WHERE usuario1_id = %s OR usuario2_id = %s'''
        cursor.execute(sql, (usuario_id, usuario_id))
        dados = cursor.fetchall()
        cursor.close()
        con.close()
        return [Amizade(*linha) for linha in dados]

    @staticmethod
    def excluir(amizade_id: int):
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM amizades WHERE id_amizade = %s"
        cursor.execute(sql, (amizade_id,))
        con.commit()
        cursor.close()
        con.close()
        print(f"Amizade com ID {amizade_id} excluída com sucesso!")

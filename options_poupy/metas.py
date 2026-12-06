import poupy_db.conect_db as conect_db
import pymysql

def criar_meta(nome_meta, valor_alvo, data_alvo, id_user):
    with conect_db.cursor as cursor:
        cursor.execute(f"""
        INSERT INTO metas VALUES
        (DEFAULT,{nome_meta},{valor_alvo},{data_alvo},{id_user});
        """)
    
    return print("Meta adicionado com sucesso !")

def excluir_meta(id):
    with conect_db.cursor() as cursor:
        # Descobra qual será o erro do mysql para apagar a meta ativo, para inserir um exceção onde retorne um mensagem para o usuario

        try:                
            cursor.execute(f"""
            DELETE FROM metas WHERE id_meta={id};
            """)
            cursor.commit()
        except pymysql.MySQLError as erro:
            cursor.close()
            return print("Erro no exclusão de lançamento dentro do SQL: ",erro)
        finally:
            cursor.close()
            
    return print("Meta excluida com Sucesso !")

def editar_meta(novo_nome, nova_valor_alvo, nova_data_alvo, id):
    try:
        with conect_db.cursor() as cursor:
            cursor.execute(f"""
            UPDATE lancamento SET nome={novo_nome}, valor_alvo={nova_valor_alvo}, data_alvo={nova_data_alvo} WHERE id_meta = {id};
            """)
            cursor.commit()
    except pymysql.MySQLError as erro:
        cursor.close()
        return print("Erro no salvamento dentro do SQL: ",erro)
    finally:
        cursor.close()

    return print("Alteração feita com sucesso !!!")
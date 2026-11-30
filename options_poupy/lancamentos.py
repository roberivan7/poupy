import poupy_db.conect_db as conect_db
import pymysql

def cadastrar_lancamento(self, descricao, valor, categoria_id, meta_id):
    self.descricao = descricao
    self.valor = valor
    self.categoria_id = categoria_id
    self.meta_id = meta_id

    with conect_db.dados_conexao.cursor() as cursor: # Aqui irá incluir valores dentro da tabela de lançamentos
        cursor.execute("SELECT MAX(id) FROM dados_usuario;")
        linha = cursor.fetchone()

        cursor.execute("""
        INSERT INTO lancamentos VALUES
        (DEFAULT, DAFAULT, %s, %d, %d, %d, %d);
        """%(descricao, valor, meta_id, categoria_id,linha))
        cursor.commit()

    return print("Valores do Lançamento foram salvo com Sucesso !")

def excluir_lancamento():
    with conect_db.cursor as cursor:
        cursor.execute("""
        
        """) 

def editar_lancamento(novo_valor, nova_desc, id):
    
    try:
        with conect_db.cursor as cursor:
            cursor.execute(f"""
            UPDATE lancamento SET valor={novo_valor}, descricao={nova_desc} WHERE id_lancamento = {id};
            """)
            cursor.commit()
    except pymysql.MySQLError as erro:
        print("Erro no salvamento dentro do SQL: ",erro)
    finally:
        cursor.close()

    return print("Alteração feita com sucesso !!!")
    
 

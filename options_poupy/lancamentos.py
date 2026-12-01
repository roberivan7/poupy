import poupy_db.conect_db as conect_db
import pymysql
import calendar

def cadastrar_lancamento(descricao, valor, categoria_id, meta_id, id_user):
    # self.descricao = descricao
    # self.valor = valor
    # self.categoria_id = categoria_id
    # self.meta_id = meta_id

    with conect_db.dados_conexao.cursor() as cursor: # Aqui irá incluir valores dentro da tabela de lançamentos
        cursor.execute("""
        INSERT INTO lancamentos VALUES
        (DEFAULT, DAFAULT, %s, %d, %d, %d, %d);
        """%(descricao, valor, meta_id, categoria_id,id_user))
        cursor.commit()
    # ======================== Moficar valores dentro do saldo ============================================

        # cursor.execute("""
        # SELECT MAX(id_lancamento) FROM lancamentos;
        # """) #-> Aqui seria para pegar o lançamento mais recente da tabela
        # linha_id = cursor.fetchone()

        cursor.execute(f"""
        SELECT valor FROM lancamentos WHERE id_lancamento = MAX(id_lancamento);
        """)
        valor_id = cursor.fetchone()

        cursor.execute(f"""
        SELECT saldo FROM dados_usuario;
        """)
        saldo_atual = cursor.fetchone()

        cursor.execute(f"""
        SELECT lancamentos.valor, categoria.tipo
        FROM lancamentos
        JOIN INNER categoria ON lancamentos.id_lancamento = categoria.id_categoria
        WHERE lancamentos.id_lancamento = {valor_id}
        """)
        tipo_valor = cursor.fetchone()


        if(tipo_valor[1] == 'despesa' or tipo_valor[1] == 'doacao' or tipo_valor[1] == 'emprestimo'):
            cursor.execute(f"""
                           UPDATE dados_usuario SET saldo={saldo_atual - tipo_valor[1]} WHERE id = 1;
                           """)
            cursor.commit() # aqui foi diminuido um valor, e esse valor foi atualizado dentro do saldo.
        elif(tipo_valor[1] == 'receita'):
            cursor.execute(f"""
                           UPDATE dados_usuario SET saldo={saldo_atual + tipo_valor[1]} WHERE id = 1;
                           """)
            cursor.commit() # aqui foi adicionado um novo valore dentro do saldo.
            


    return print("Valores do Lançamento foram salvo com Sucesso !")

def excluir_lancamento(id):
    with conect_db.cursor() as cursor:
        try:                
            cursor.execute(f"""
            DELETE FROM categoria WHERE id_lancamento={id};
            """)
            cursor.commit()
        except pymysql.MySQLError as erro:
            cursor.close()
            return print("Erro no salvamento dentro do SQL: ",erro)
        finally:
            cursor.close()
            
    return print("Categoria excluida com Sucesso !")

def editar_lancamento(novo_valor, nova_desc, id):
    try:
        with conect_db.cursor() as cursor:
            cursor.execute(f"""
            UPDATE lancamento SET valor={novo_valor}, descricao={nova_desc} WHERE id_lancamento = {id};
            """)
            cursor.commit()
    except pymysql.MySQLError as erro:
        cursor.close()
        return print("Erro no salvamento dentro do SQL: ",erro)
    finally:
        cursor.close()

    return print("Alteração feita com sucesso !!!")
 
def listar_lancamentos(mes, ano, id_user): # listagem de transações referemte ao mês
    comeca_dia, total_dias = calendar.monthrange(ano,mes) # os parametros somente numeros inteiro
    
    with conect_db.cursor() as cursor:
        cursor.execute(f"""
        SELECT criado_em, descricao, valor, fk_metas_id_meta, fk_categoria_id_categoria, fk_Dados_usuario_id
        FROM lancamentos
        WHERE fk_Dados_usuario_id = {id_user} AND criado_em BETWEEN '{ano}-{mes}-01' AND '{ano}-{mes}-{total_dias}' 
        ORDE BY criado_em ASC;
        """)
        linha = cursor.fetchmany() # essa variavel irá retorna todos os valores num formato de tuplas
    
    return linha # retorno de tuplas    


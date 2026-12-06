import poupy_db.conect_db as conect_db

def mostrar_categorias():
    with conect_db.dados_conexao.cursor() as cursor:
        cursor.execute("SELECT * FROM categoria;")
        

# criar uma funcionalidade de criação de categorias

# Descobra qual será o erro do mysql para apagar a categoria ativo, para inserir um exceção onde retorne um mensagem para o usuario

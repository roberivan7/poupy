import poupy_db.conect_db as conect_db

def mostrar_categorias():
    with conect_db.dados_conexao.cursor() as cursor:
        cursor.execute("SELECT * FROM categoria;")
        

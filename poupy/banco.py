import pymysql

dados_conexao = pymysql.connect (
    host="localhost",
    database="poupy_db",
    user="ivan",
    password="123",
)

# voce precisa criar um logica para fechar a conexão com o banco de dados.
#dados_conexao.close() # aqui voce esta fechando o banco de dados.

import banco

def cadastro_usuario(nomeUser, dataNasc):
    while(True):
        response = str(input(f"""
        As informações incluida estão corretas ?
        
        Nome do Usuario: {nomeUser}
        
        Data de Nascimento: {dataNasc}
        
        -----------------------------------------
        
        [s] - Sim
        [n] - Não
        """).lower())

        if response == "n":
            return print("Informações incorretas, tente novamente !!!")
        elif response != "s":
            print("Informação não reconhecida\nTente Novamente !!!")
            continue
        break # Para o loop
    
    try:
        with banco.dados_conexao.cursor() as cursor:
            cursor.execute("INSERT INTO usuario VALUES (%s,%s);",(nomeUser,conversor_data(dataNasc)))
            cursor.commit()
            print("Informações incluidas com sucesso !!!")
    finally:
        cursor.close()

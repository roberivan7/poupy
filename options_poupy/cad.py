import pymysql
import poupy_db.conect_db as conect_db
import services_py as service

def cadastro_usuario(nomeUser, dataNasc):
    while(True):
        response = input(f"""
        As informações incluida estão corretas ?
        
        Nome do Usuario: {nomeUser}
        
        Data de Nascimento: {dataNasc}
        
        -----------------------------------------
        
        [s] - Sim
        [n] - Não

        ->: """).lower()

        if response == "n":
            return print("Informações incorretas, tente novamente !!!")
        elif response == "s":
            break # Para o loop
        elif response != "s":
            print("Informação não reconhecida\nTente Novamente !!!")
            continue
    
    try:
        with conect_db.dados_conexao.cursor() as cursor:
            cursor.execute("INSERT INTO usuario VALUES (DEFAULT,%s,%s,DEFAULT);",(service.conversor_data(dataNasc),nomeUser))
            cursor.commit()
            print("Informações incluidas com sucesso !!!")

    # ======================= Inclusão das categorias padrão =======================
            cursor.execute("SELECT MAX(id) FROM dados_usuario;")
            linha = cursor.fetchone()
            
            cursor.execute(f"""
            INSERT INTO categoria VALUES 
            (DEFAULT,'Moradia','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Alimentação','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Transporte','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Saúde','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Lazer','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Contas','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Sonho','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Outros','true','despesa','variavel',{linha[0]}),
            (DEFAULT,'Salário','true','receita','fixo',{linha[0]}),
            (DEFAULT,'Renda Extra','true','receita','extra',{linha[0]});
            """)
            cursor.commit()

    except pymysql.MySQLError as erro:
        cursor.rollback() # desfaz se deu erro 
        return print(f"Erro do banco: {erro}")
    finally:
        cursor.close()
    return print("Dados do Usuário salvo com Sucesso !")

def firstAccess():
    print("""
          ██████╗  ██████╗ ██╗   ██╗██████╗ ██╗   ██╗
          ██╔══██╗██╔═══██╗██║   ██║██╔══██╗╚██╗ ██╔╝
          ██████╔╝██║   ██║██║   ██║██████╔╝ ╚████╔╝
          ██╔═══╝ ██║   ██║██║   ██║██╔═══╝   ╚██╔╝
          ██║     ╚██████╔╝╚██████╔╝██║        ██║
          ╚═╝      ╚═════╝  ╚═════╝ ╚═╝        ╚═╝
        
          Bem-vindo(a) ao Poupy! Seu dinheiro organizado, sem perder tempo.
                       """)
    
    print(" 😀 Percebe que você é novo Aqui, para continuar preciso de alguns dados !!!\n\n")
    nameUser = input("Qual é o seu nome completo ->: ")
    ageUser = input("""
                    Qual é a sua data de nascimento ?
                    obs: informe nesse formato "dd/mm/aaaa"
                    ->: """)
    cadastro_usuario(nameUser,ageUser)
    

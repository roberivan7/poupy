import poupy_db.conect_db as conect_sb
import options_poupy.cad as cad
import services_py as service

# boas vinda e cadastro
def existiUser():
    with conect_sb.cursor() as cursor:
        cursor.execute("""
        SELECT id FROM dados_user WHERE id=1;
        """)
        retorno = cursor.fetchone()

    if retorno == "NULL":
        cad.firstAccess()
    
    return print("""
          ██████╗  ██████╗ ██╗   ██╗██████╗ ██╗   ██╗
          ██╔══██╗██╔═══██╗██║   ██║██╔══██╗╚██╗ ██╔╝
          ██████╔╝██║   ██║██║   ██║██████╔╝ ╚████╔╝
          ██╔═══╝ ██║   ██║██║   ██║██╔═══╝   ╚██╔╝
          ██║     ╚██████╔╝╚██████╔╝██║        ██║
          ╚═╝      ╚═════╝  ╚═════╝ ╚═╝        ╚═╝
        
          Bem-vindo(a) ao Poupy! Seu dinheiro organizado, sem perder tempo.
                       """)

existiUser()



while True:
    match service.mostrarMenu():
        case 1:
            print("💰 Registrar receita")
        case 2:
            print("💸 Registrar despesa")
        case 3:
            print("📋 Ver transações")
        case 4:
            print("🏷️  Categorias")
        case 5:
            print("🚦 Definir limite de gastos")
        case 6:
            print("⚠️  Ver alertas de orçamento")
        case 7:
            print("🎯 Metas de economia")
        case 8:
            print("📊 Ver desempenho do mês")
        case 9:
            print("📁 Exportar planilha (.xlsx)")
        case 0:
            print("🚪 Saindo... Até logo! 🙂")
            break
        case _:
            print("❌ Opção inválida, escolha de 0 a 9.")



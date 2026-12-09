# from nt import replace

def conversor_moeda(valor_moeda):
    return valor_moeda.replace('.','').replace(',','.');

def conversor_data(data): # Converte para o banco de dados
    return data.strptime('%yyyy-%mm-%dd').date()

def conversor_data_para_br(data): # Converte para o formato brasileiro
    return data.strtime('%dd/%mm/%yyyy')

def mostrarMenu():
    while True:
        try:
            menu = print(int(input("""
            ========== 🐷 MENU POUPY 🐷 ==========
            1 - 💰 Registrar receita
            2 - 💸 Registrar despesa
            3 - 📋 Ver transações
            4 - 🏷️  Categorias
            5 - 🚦 Definir limite de gastos
            6 - ⚠️  Ver alertas de orçamento
            7 - 🎯 Metas de economia
            8 - 📊 Ver desempenho do mês
            9 - 📁 Exportar planilha (.xlsx)
            0 - 🚪 Sair
            ======================================""")))
            break
        except ValueError:
            print("❌ Digite apenas números, por favor.")
            continue
    return menu
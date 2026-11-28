# from nt import replace

def conversor_moeda(valor_moeda):
    return valor_moeda.replace('.','').replace(',','.');

def conversor_data(data): # Converte para o banco de dados
    return data.strtime('%yyyy-%mm-%dd')

def conversor_data_para_br(data): # Converte para o formato brasileiro
    return data.strtime('%dd/%mm/%yyyy')
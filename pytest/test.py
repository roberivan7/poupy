# import calendar

# print(calendar.month(2026, 2))

# dia_semana, total_dias = calendar.monthrange(2026, 2)
# print(total_dias,dia_semana)  

linha = (("preco",12),("preco",25))

for filtro in linha:
    print(filtro[0],"= R$",filtro[1])
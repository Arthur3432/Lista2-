print("\n" + "=" * 50)
print("Exercício 10 - Análise de Vendas Mensais")
print("=" * 50)
 
meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho"]
vendas = []
 
for mes in meses:
    valor = float(input(f"Vendas de {mes}: R$ "))
    vendas.append(valor)
 
total = 0.0
for v in vendas:
    total += v
 
media = total / 6
 
acima_media = 0
for v in vendas:
    if v > media:
        acima_media += 1
 
print(f"\nTotal de vendas no período : R$ {total:.2f}")
print(f"Média mensal               : R$ {media:.2f}")
print(f"Meses acima da média       : {acima_media} mês(es)")

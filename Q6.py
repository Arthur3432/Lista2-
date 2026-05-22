print("\n" + "=" * 50)
print("Exercício 6 - Consumo de matéria-prima (7 produtos)")
print("=" * 50)
 
consumos = []
for i in range(1, 8):
    kg = float(input(f"Consumo (kg) do produto {i}: "))
    consumos.append(kg)
 
total = 0.0
for kg in consumos:
    total += kg
 
maior_consumo = consumos[0]
produto_maior = 1
for i in range(len(consumos)):
    if consumos[i] > maior_consumo:
        maior_consumo = consumos[i]
        produto_maior = i + 1
 
print(f"\nConsumo total       : {total:.2f} kg")
print(f"Produto que mais consome: Produto {produto_maior} ({maior_consumo:.2f} kg)")
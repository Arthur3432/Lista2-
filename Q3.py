print("\n" + "=" * 50)
print("Exercício 3 - Média de 20 valores reais")
print("=" * 50)
 
soma = 0.0
for i in range(1, 21):
    valor = float(input(f"Digite o valor {i}/20: "))
    soma += valor
 
media = soma / 20
print(f"\nMédia dos 20 valores: {media:.2f}")
 
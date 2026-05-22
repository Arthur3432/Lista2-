print("\n" + "=" * 50)
print("Exercício 4 - Maior, menor e média de 5 números")
print("=" * 50)
 
numeros = []
for i in range(1, 6):
    num = float(input(f"Digite o número {i}/5: "))
    numeros.append(num)
 
maior = numeros[0]
menor = numeros[0]
soma = 0.0
 
for num in numeros:
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    soma += num
 
media = soma / 5
print(f"\nMaior número : {maior}")
print(f"Menor número : {menor}")
print(f"Média        : {media:.2f}")
 
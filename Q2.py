print("\n" + "=" * 50)
print("Exercício 2 - Múltiplos de n de 1 até 10")
print("=" * 50)
 
n = int(input("Digite um número inteiro: "))
print(f"Múltiplos de {n} de 1 até 10:")
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
 
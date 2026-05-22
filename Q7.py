print("\n" + "=" * 50)
print("Exercício 7 - Números divisíveis por 4")
print("=" * 50)
 
print("Digite 8 números inteiros:")
divisíveis = []
for i in range(1, 9):
    num = int(input(f"  Número {i}: "))
    if num % 4 == 0:
        divisíveis.append(num)
 
if divisíveis:
    print(f"\nNúmeros divisíveis por 4: {divisíveis}")
else:
    print("\nNenhum número é divisível por 4.")
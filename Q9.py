print("\n" + "=" * 50)
print("Exercício 9 - Triângulo invertido de asteriscos")
print("=" * 50)
 
n = int(input("Digite o valor de n: "))
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()
 
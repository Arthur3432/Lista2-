print("\n" + "=" * 50)
print("Exercício 5 - Contar dígitos de um número")
print("=" * 50)
 
numero = input("Digite um número inteiro positivo: ")
contador = 0
for digito in numero:
    if digito.isdigit():
        contador += 1
 
print(f"O número {numero} possui {contador} dígito(s).")
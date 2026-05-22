print("\n" + "=" * 50)
print("Exercício 8 - Contar ocorrências de um dígito")
print("=" * 50)
 
numero_str = input("Digite um número inteiro: ")
digito = input("Digite um dígito (0-9): ")
 
contador = 0
for c in numero_str:
    if c == digito:
        contador += 1
 
print(f"O dígito {digito} aparece {contador} vez(es) no número {numero_str}.")
 
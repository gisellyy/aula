numeros = []

for i in range(6):
     Valor = int(input("insira o numero"))
     numeros.append(Valor)

soma = sum(numeros)
maior = max(numeros) 
menor = min(numeros) 
media = soma / len(numeros) 

print(f"A soma dos numeros é {soma}")
print(f"O maior dos numeros é {maior}")
print(f"A menor dos numeros é {menor}")
print(f"A media dos numeros é {media}")
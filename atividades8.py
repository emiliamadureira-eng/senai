maior = float()
menor = float()
soma = 0
medição: any 
for cont in range (8):
    temperatura = float(input(f"digite a {cont + 1} medição:"))
    soma += medição 
    if cont == 0:
      maior = medição 
      menor = medição

    if medição > maior: 
      maior = medição
    if medição < menor: 
     menor = temperatura 
    if temperatura > 100:
      acima_100 += 1 
media = soma/10

print(f"A maior temperatura foi {maior} ")
print(f"A menor temperatura foi {menor} ")
print(f"A média das temperaturas foi {media} ")
print(f"A temperatura ultrapassou 100°C {acima_100} vezes")
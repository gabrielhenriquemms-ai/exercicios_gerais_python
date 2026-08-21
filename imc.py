# Calculadora de imc com replace e while

altura = float(input("Informe sua altura: ").replace(",", "."))
peso = float(input("Informe seu peso: ").replace(",", "."))

while altura <= 0 or altura > 3:
    altura = float(input("Informe sua altura corretamente. Ex: 1.80: ").replace(",", "."))
while peso <= 0 or peso > 500:
    peso = float(input("Informe seu peso corretamente: Ex: 80.50: ").replace(",", "."))

imc = peso / (altura * altura)

if imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Peso normal")    
elif imc < 30:
    print("Sobrepeso")    
else:
    print("Obesidade")
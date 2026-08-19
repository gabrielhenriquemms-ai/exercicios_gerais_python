# Cobrança de estacionamento a depender da quantidade de horas
hr1 = int
hr1 = 6
hradc = int
hradc = 3
hrpermanencia = int(input("Digite a quantidade de horas que o veiculo permanceceu no estacionamento: "))

if hrpermanencia == 1:
    print("Cobre o valor minimo de R$ 6,00")
elif hrpermanencia > 1 and hrpermanencia < 13:
    print(f"Cobre o valor de R${hr1 + (hradc * hrpermanencia) - 3},00")
else:
    print(f"Cobre a tarífa maxima de R$40,00")
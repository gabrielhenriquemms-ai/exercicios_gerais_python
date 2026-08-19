# Conversão de temperatura celsius para fahrenheit e definição de clima
celsius = float(input("Digite a temperatura em celsius:"))
fahrenheit = (celsius * 1.8) + 32
print(f"A temperatura em Fahrenheit é: {fahrenheit}")
if celsius <= 15:
    print("Está frio!")
elif celsius <= 28:
    print("Tá deboa pae")
else: 
    print("Está quente!")

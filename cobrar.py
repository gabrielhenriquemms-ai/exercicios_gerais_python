# Cobrar mais a depender do preço
print("Informe o Valor do produto:")
preco = float(input())
if preco >= 150:
    print(f"Cobrar {preco} ao cliente.")
else:
    print(f"Cobrar {preco+15} ao cliente.")
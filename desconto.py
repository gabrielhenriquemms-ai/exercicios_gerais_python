# desconto a depender do preço
num = float(input("Digite o valor do produto: "))
if num >= 500:
    print(f"O valor do desconto é R${num*0.15}, logo o valor é: R${num*0.85}")
elif num >= 200:
    print(f"O valor com desconto é: R${num*0.10}, logo o valor é: R${num*0.90}") 
else:
    print(f"O produto não recebe desconto, logo o valor é: R${num}") 
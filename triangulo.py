# Verificar se os lados podem formar um triangulo
ladoa = float(input("Digite o lado A: "))
ladob = float(input("Digite o lado B: "))
ladoc = float(input("Digite o lado C: "))

if ladoa + ladob > ladoc and ladoa + ladoc > ladob and ladob + ladoc > ladoa:
    print("Os lados podem formar um triangulo")
else:
    print("Os lados não podem formar um triangulo")
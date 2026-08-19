# Calcula se o aluno foi aprovado ou reprovado
media = float(input("Digite a média do Aluno: "))
frequencia = int(input("Digite a porcentagem de frequência do Aluno: "))
if media >= 7 and frequencia >= 75:
    print ("Aprovado")
elif media <=6.9 and frequencia >= 75:
        print ("Reprovado por média")
elif media >= 7 and frequencia <= 74.9:
    print ("Reprovado por frequência")   
else:
    print ("Reprovado")
nota1 = float(input("insira a primeira nota do aluno:"))
nota2 = float(input("insira a segunda nota do aluno:"))
nota3 = float(input("insira a terceira nota do aluno:"))
nota4 = float(input("insira a quarta nota do aluno:"))
media=(nota1 + nota2 + nota3 + nota4)/4
print("A média do aluno é:",media)
if media >= 7:
    print("aluno esta aprovado")
else:
    print("aluno esta reprovado")  
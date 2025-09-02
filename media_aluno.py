# Media estudantes
# entrada
nome = input('digite nome aluno:')
nota1 = float(input(' Digite a primeira nota:'))
nota2 = float(input(' Digite a segunda nota:'))
nota3 = float(input(' Digite a terceira nota:'))
#processamento
media = ( nota1 + nota2 + nota3 ) /3
# Saída
print(f'A média é:{media:.2f}')
if media >= 7:
    print(f" aluno: {nome}")
    print ('Aprovado') 
elif media >= 3:
    print(f"aluno: {nome}")
    print ('Recuperação')
    

else:
    print(f"aluno: {nome}")
    print ('Reprovado')
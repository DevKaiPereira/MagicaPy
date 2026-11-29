print("Bem vindo ao Teste do Detran!")
print()
nome = input("Digite seu nome: ")
print()


idade = int(input("Digite sua idade: "))
contagem = 18 - idade

if idade >= 18:
    print("Você é maior de idade e pode tirar sua carteira de motorista!")
elif idade <= 18:
    print(nome + ', você tem ' + str(idade) + ' anos e faltam ' + str(contagem) + ' anos para poder tirar sua carteira de motorista.')
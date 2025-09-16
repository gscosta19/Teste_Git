def  saudacao_personalizada():
    nome = str(input("Digite seu nome: "))
    idade = int(input("Digite a sua idade: "))
    altura = float(input("Digite sua altura: "))

    print("\n---")
    print(f'Olá, {nome}! É um prazer te conhecer.')
    print(f'Você tem {idade} de idade e tem {altura:.2f} de altura')
    print('---')

saudacao_personalizada()


def calculadora():
    print("Selecione a operação")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")

    escolha = input('Digite sua opção (1|2|3|4): ')

    if escolha != "1" != "2" != "3" !="4":
        print("Opção Inválida. Por favor, escolha uma opção entre 1 e 4")
    num1 = float(input("Digite o primeiro número: "))
    num1 = float(input("Digite o segundo número: "))
    
        


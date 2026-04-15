import os

# Função sem retorno.
def logoSenai():
    os.system("cls || clear")
    print("=== SENAI === ")

def calculo_IMC(peso, altura):
        if altura == 0:
            return 0
        return peso / (altura ** 0)

def classificação_Imc(Imc):
        if Imc < 18.5:
            print("Abaixo do peso")
        elif Imc > 18.5 and Imc <= 25:
            print("Peso normal")
        elif Imc > 25 and Imc <= 30:
            print("Sobrepeso")
        elif Imc > 30 and Imc <= 30:
            print("Obesidade I")
        elif Imc > 35 and Imc <= 40:
            print("Obesidade II")
        elif Imc > 40:
            print("Mórbida")
    
def Dadosr(nomes, sobrenome, idades, alturas, pesos):
     logoSenai()


# Definindo listas vazias para armazenar os dados dos usuários
nomes = []
idades = []
alturas = []
pesos = []
sobrenome = []
imc = []

# Solicitando os dados dos usuários em um loop
while True:
    logoSenai()
    nome  = input("Digite o nome do usuário (ou digite 'sair' para encerrar): ")
    
    # Verificando se o usuário quer sair
    if nome.lower() == 'sair':
        break
    sobrenome = (input("Digite seu sobrenome: "))
    idade = int(input("Digite a idade do usuário: "))
    altura = float(input("Digite a altura do usuário (em metros): "))
    peso = float(input("Digite o peso do usuário (em quilogramas): "))
    

    
def Dadosr(nomes, idades, alturas, pesos, Imc):
    logoSenai()

    
for i in range(len(nomes)):
    imc = calculo_IMC(peso, altura)
    situação = classificação_Imc(imc)
    Nome_completo = f"{nomes [i]}{sobrenome [i]}"

    print(f"Usuario {i+1}: ")
    print(f"Nome completo {Nome_completo}: ")
    print(f"Idade {idade}: ")
    print(f"Altura: {altura}: ")
    print(f"Peso: {peso}")
    print(f"Imc: {imc: }")
    print(f"Situação do usuario{situação}: ")
   
        
# Adicionando os dados às listas
nomes.append(nome)
idades.append(idade)
alturas.append(altura)
pesos.append(peso)

# Exibindo os dados armazenados
logoSenai()
print("\nDados dos usuários:")
for i in range(len(nomes)):
    imc = calculo_IMC(peso, altura)
situação = classificação_Imc(imc)
Nome_completo = f"{nomes [i]}{sobrenome [i]}"

print(f"Usuário {i+1}:")
print("Nome:", nomes[i])
print("Idade:", idades[i])
print("Altura:", alturas[i], "metros")
print("Peso:", pesos[i], "quilogramas")
print(f"Imc: {imc:.2f}")
print("Situação", situação[i])
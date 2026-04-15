import os

os.system("cls")
# Variáveis para armazenar os números
Vetor_numeros = []
Quantidades_numeros = 5

print("Adicionando 5 notas")
for i in range(Quantidades_numeros):
    numero = int(input(f"Digite a {i+1}ªnumeros: "))
    Vetor_numeros.append(numero)
# Variáveis para armazenar as estatísticas
quantidade_pares = 0
quantidade_impares = 0
quantidade_negativos = 0
quantidade_positivos = 0

# Processando cada número
def pares_numero(numero):
    for i in range(numero):
        if numero % 2 == 0:
            quantidade_pares =+ numero
    
def impares_numero(numero):
    if numero %2 == 1:
        quantidade_impares =+ numero    


def pares_somar(quantidades_pares):
    total_pares =quantidade_pares += numero

def impares_somar(quantidades_impares):
    total_impares = sum(quantidade_impares)

def negativos(numero):
    if numero < 0:
        quantidade_negativos =+ numero

def positivos(numero):
    if numero > 0:
        quantidade_positivos =+ numero

def soma_gerais(numero):
    sum(numero)

def minimo_numeros(numero):
    min(numero)

def maximo_numeros(numero):
    max(numero)
    
# Calculando as médias

def mediar(numero):
    media = numero/5

# Chamando as variaveis
pares = pares_numero(numero)
impares = impares_numero(numero)
somar_pares = pares_somar(quantidade_pares)
somar_impares = impares_somar(quantidade_impares)
positivo = positivos(numero)
negativo = negativos(numero)
soma_geral = soma_gerais(numero)
minimo_numero = minimo_numeros(numero)
maximo_numero = maximo_numeros(numero)
media = mediar(numero)

#Exibindo 
print(f"Pares: {pares}")
print(f"impares: {impares}")
print(f"soma dos pares: {somar_pares}")
print(f"soma dos impares: {somar_impares}")
print(f"positivos: {positivo}")
print(f"negativos: {negativo}")
print(f"soma geral: {soma_geral}")
print(f"minimo numero: {minimo_numero}")
print(f"maximo numero: {maximo_numero}")
print(f"media dos numeros: {media}")

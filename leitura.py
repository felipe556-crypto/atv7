import csv

arquivo = input("Digite o nome do arquivo CSV a ser lido: ")

try:
    with open(arquivo, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for linha in reader:
            print(linha)
except FileNotFoundError:
    print("Erro: Arquivo não encontrado.")
except Exception as e:
    print(f"Ocorreu um erro ao ler o arquivo: {e}")
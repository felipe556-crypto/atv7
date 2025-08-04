import csv

dados = [
    ["João", 25, "São Paulo"],
    ["Maria", 30, "Rio de Janeiro"],
    ["Pedro", 22, "Belo Horizonte"]
]

arquivo = input("Digite o nome do arquivo CSV para salvar os dados: ")

try:
    with open(arquivo, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Nome", "Idade", "Cidade"])
        writer.writerows(dados)
    print(f"Dados gravados com sucesso no arquivo '{arquivo}'.")
except Exception as e:
    print(f"Ocorreu um erro ao gravar o arquivo: {e}")
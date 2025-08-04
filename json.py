import json

dados = {
    "nome": "Ana",
    "idade": 28,
    "cidade": "Salvador"
}

arquivo = input("Digite o nome do arquivo JSON: ")

try:
    with open(arquivo, 'w', encoding='utf-8') as file:
        json.dump(dados, file, ensure_ascii=False, indent=4)
    with open(arquivo, 'r', encoding='utf-8') as file:
        dados_lidos = json.load(file)
        print(dados_lidos)
except FileNotFoundError:
    print("Erro: Arquivo não encontrado.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
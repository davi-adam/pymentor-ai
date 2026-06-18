import json
from unidecode import unidecode

try:
    with open('data/conhecimento.json', 'r', encoding='utf-8') as arquivo:
        conhecimento = json.load(arquivo)

except FileNotFoundError:
    print("Erro: arquivo 'conhecimento.json' não encontrado.")
    exit()

except json.JSONDecodeError:
    print("Erro: o arquivo JSON está inválido.")
    exit()

print("=== PyMentor AI ===")
print("Seu assistente para aprender conceitos básicos de Python.")
print("Digite 'sair' para encerrar o programa.\n")

while True:

    try:
        pergunta = unidecode(
            input("Pergunta: ").strip().lower()
        )

        if pergunta == 'sair':
            print("\nEncerrando o PyMentor AI. Até a próxima!")
            break

        encontrou = False

        for tema, informacoes in conhecimento.items():

            if tema in pergunta:

                print("\n" + "=" * 40)
                print(f"Tema: {tema}")
                print("=" * 40)

                print(informacoes['descricao'])

                if "exemplo" in informacoes:
                    print(f"\nExemplo: {informacoes['exemplo']}")

                print("=" * 40)

                encontrou = True

        if not encontrou:

            print("\nDesculpe, não encontrei informações sobre esse tema.")

            print("\nVocê pode perguntar sobre:")

            for tema in conhecimento.keys():
                print(f"- {tema}")

        print()

    except Exception as erro:
        print(f"\nOcorreu um erro inesperado: {erro}")
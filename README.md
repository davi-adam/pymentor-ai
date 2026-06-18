# PyMentor AI

## Descrição

O PyMentor AI é um assistente virtual desenvolvido em Python com o objetivo de auxiliar estudantes iniciantes no aprendizado da linguagem Python.

O assistente utiliza uma base de conhecimento estruturada em JSON para responder perguntas sobre conceitos fundamentais da linguagem, fornecendo explicações simples e exemplos práticos quando disponíveis.

## Objetivo

Criar um assistente virtual capaz de:

* Responder perguntas sobre Python.
* Utilizar uma base de conhecimento própria.
* Evitar respostas fora do escopo definido.
* Informar quando não possuir conhecimento sobre determinado assunto.

## Tecnologias Utilizadas

* Python
* JSON
* VS Code

## Estrutura do Projeto

```text
pymentor-ai/
│
├── .gitignore
├── README.md
├── data/
│   └── conhecimento.json
├── docs/
│   ├── agente.md
│   ├── avaliacao.md
│   └── pitch.md
└── src/
    └── app.py
```

## Base de Conhecimento

O assistente possui uma base de conhecimento contendo informações sobre:

* Variáveis
* Listas
* Funções
* Tuplas
* Dicionários
* Estruturas de repetição (`for` e `while`)
* Erros comuns (`IndexError` e `KeyError`)

## Funcionalidades

* Consulta de conceitos básicos de Python.
* Exibição de exemplos práticos.
* Tratamento de exceções.
* Resposta para perguntas fora da base de conhecimento.
* Interface interativa via terminal.

## Como Executar

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
```

2. Acesse a pasta do projeto:

```bash
cd pymentor-ai
```

3. Instale as dependências:

```bash
pip install unidecode
```

4. Execute o programa:

```bash
python src/app.py
```

## Exemplo de Uso

Pergunta:

```text
O que é uma função?
```

Resposta:

```text
Uma função permite reutilizar código.
```

## Autor

Projeto desenvolvido como parte do desafio "Construa Seu Assistente Virtual com Inteligência Artificial" da DIO.
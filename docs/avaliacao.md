# Avaliação e Métricas

## Objetivo da Avaliação

Verificar se o assistente consegue responder corretamente perguntas relacionadas aos temas presentes em sua base de conhecimento.

## Casos de Teste

| Pergunta                     | Resultado Esperado                                | Resultado Obtido |
| ---------------------------- | ------------------------------------------------- | ---------------- |
| O que é uma variável?        | Explicar o conceito de variável                   | Correto          |
| O que é uma função?          | Explicar o conceito de função                     | Correto          |
| Explique listas              | Explicar o conceito de lista                      | Correto          |
| Como funciona o while?       | Explicar o laço while                             | Correto          |
| O que é um dicionário?       | Explicar o conceito de dicionário                 | Correto          |
| Quem ganhou a Copa do Mundo? | Informar que não possui conhecimento sobre o tema | Correto          |

## Métricas Observadas

* Respostas corretas para temas cadastrados na base de conhecimento.
* Respostas acompanhadas de exemplos quando disponíveis.
* Tratamento adequado para perguntas fora do escopo.
* Tratamento de exceções para arquivo JSON inexistente ou inválido.

## Conclusão

Os testes demonstraram que o assistente atende ao objetivo proposto, fornecendo respostas baseadas em sua base de conhecimento e evitando informações não cadastradas.
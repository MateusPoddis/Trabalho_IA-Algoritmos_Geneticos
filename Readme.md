## Disciplina: GCC 128 - Inteligência Artificial (UFLA)

Este repositório contém a implementação de um **Algoritmo Genético (AG)** clássico estruturado em Python, desenvolvido como parte das atividades práticas da disciplina de Inteligência Artificial. O objetivo principal do algoritmo é encontrar o valor de $x$ que maximiza a função matemática descrita abaixo, dentro de um intervalo numérico predefinido.

---

##  Objetivo do Problema

O algoritmo foi projetado para maximizar a seguinte função matemática:
$$f(x) = x^2 - 3x + 4$$

No intervalo contínuo de:
$$X = [-10, +10]$$

---

##  Detalhes da Implementação

A aplicação foi desenvolvida utilizando o paradigma de Orientação a Objetos em Python, dividida em duas entidades principais:

### 1. Classe `Individuo`
Responsável por modelar e gerir cada solução potencial (cromossoma):
* **Codificação Binária:** O valor de $x$ é representado internamente por um vetor de bits (binário).
* **Decodificação:** Transforma o vetor de bits de volta para um valor decimal correspondente dentro do intervalo $[-10, +10]$ por meio de mapeamento linear.
* **Avaliação de Aptidão (Fitness):** Calcula a qualidade do indivíduo aplicando o valor de $x$ decodificado na função alvo. A fim de tornar o código genérico, utilizou-se a função nativa `eval()` do Python para avaliar a expressão matemática passada como string.

### 2. Classe `AlgoritmoGenetico`
Responsável por gerenciar todo o ciclo evolutivo e ecossistema da população:
* **População Inicial:** Criação automática de indivíduos com cromossomas aleatórios.
* **Seleção por Torneio:** Método competitivo onde dois indivíduos são escolhidos ao acaso e o de maior aptidão vence, garantindo uma pressão seletiva justa.
* **Crossover (Cruzamento):** Operador de um ponto que combina o material genético de dois pais para gerar dois novos descendentes, respeitando a taxa de cruzamento estabelecida.
* **Mutação:** Altera aleatoriamente os bits dos novos indivíduos com base numa probabilidade pré-configurada, prevenindo a convergência prematura para máximos locais.

---

##  Hiperparâmetros Configuráveis

O código foi totalmente parametrizado através de variáveis no construtor da classe principal, permitindo flexibilidade total para a realização de testes de eficácia:

| Parâmetro | Configuração Padrão | Intervalo de Teste Recomendado |
| :--- | :---: | :---: |
| **População Inicial** | 4 indivíduos | Até 30 indivíduos |
| **Número de Gerações** | 5 gerações | Até 20 gerações |
| **Taxa de Crossover** | 70% (`0.70`) | Ajustável |
| **Taxa de Mutação** | 1% (`0.01`) | Ajustável |

---

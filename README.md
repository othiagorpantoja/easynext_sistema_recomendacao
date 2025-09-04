# Sistema de Recomendação de Produtos - Algoritmo A*

Este projeto implementa um sistema de recomendação de produtos utilizando o algoritmo A* em um grafo simplificado, onde cada produto se conecta a todos os outros produtos.

## 🎯 Objetivo

O sistema ajuda a identificar o melhor caminho entre produtos, considerando uma heurística baseada na probabilidade de conversão (a chance de o cliente comprar o produto).

## 🏗️ Arquitetura

### Componentes Principais

1. **Classe `Produto`** (`produto.py`)
   - Representa um produto com nome, categoria e probabilidade de conversão
   - Validação de entrada (probabilidade entre 0.0 e 1.0)

2. **Classe `AStarRecommendation`** (`astar_recommendation.py`)
   - Implementa o algoritmo A* para encontrar o melhor caminho entre produtos
   - Grafo simplificado onde cada produto se conecta a todos os outros
   - Função de heurística baseada na probabilidade de conversão
   - Sistema de recomendações baseado em scores

3. **Sistema de Testes** (`teste_sistema.py`)
   - Exemplos de produtos de diferentes categorias
   - Testes abrangentes do sistema
   - Demonstração detalhada do algoritmo A*

4. **Interface Principal** (`main.py`)
   - Menu interativo para usar o sistema
   - Funcionalidades para adicionar produtos, encontrar caminhos e obter recomendações

## 🚀 Como Usar

### Execução Rápida

```bash
python main.py
```

### Execução dos Testes

```bash
python teste_sistema.py
```

### Uso Programático

```python
from produto import Produto
from astar_recommendation import AStarRecommendation

# Criar sistema
sistema = AStarRecommendation()

# Adicionar produtos
produto1 = Produto("Smartphone", "Eletrônicos", 0.85)
produto2 = Produto("Notebook", "Eletrônicos", 0.78)
sistema.adicionar_produto(produto1)
sistema.adicionar_produto(produto2)

# Encontrar melhor caminho
caminho, custo = sistema.encontrar_melhor_caminho(produto1, produto2)

# Obter recomendações
recomendacoes = sistema.obter_recomendacoes(produto1, limite=5)
```

## 🧠 Algoritmo A*

### Heurística

A função de heurística é baseada na probabilidade de conversão:
```
h(produto) = 1.0 - probabilidade_conversao
```

Quanto maior a probabilidade de conversão, menor o valor heurístico (melhor).

### Custo de Transição

O custo entre dois produtos considera:
- Diferença de probabilidade de conversão
- Penalidade por mudança de categoria (0.1)

```
custo(A, B) = |prob_A - prob_B| + penalidade_categoria
```

### Grafo

- **Tipo**: Grafo completo (cada produto conecta a todos os outros)
- **Peso das arestas**: Custo de transição calculado dinamicamente
- **Orientação**: Não direcionado (custo A→B = custo B→A)

## 📊 Funcionalidades

### 1. Encontrar Melhor Caminho
- Utiliza algoritmo A* para encontrar o caminho ótimo entre dois produtos
- Considera heurística e custos reais
- Retorna o caminho e o custo total

### 2. Sistema de Recomendações
- Baseado na probabilidade de conversão
- Bonus para produtos da mesma categoria
- Ranking por score de recomendação

### 3. Estatísticas do Sistema
- Total de produtos
- Probabilidade média, máxima e mínima
- Número de categorias únicas
- Lista de categorias

## 🎮 Menu Interativo

O sistema oferece um menu com as seguintes opções:

1. **Executar demonstração completa** - Roda todos os testes
2. **Encontrar melhor caminho** - Interface para buscar caminhos entre produtos
3. **Obter recomendações** - Sistema de recomendações interativo
4. **Adicionar novo produto** - Cadastro de produtos
5. **Listar todos os produtos** - Visualização organizada por categoria
6. **Ver estatísticas** - Métricas do sistema
7. **Sair** - Encerra o programa

## 📈 Exemplos de Produtos

O sistema inclui produtos de exemplo em 5 categorias:

- **Eletrônicos**: Smartphones, notebooks, tablets, etc.
- **Roupas**: Camisetas, tênis, jaquetas, etc.
- **Casa e Jardim**: Aspiradores, panelas, cafeteiras, etc.
- **Livros**: Técnicos, romances, receitas, etc.
- **Esportes**: Bicicletas, esteiras, halteres, etc.

## 🔧 Requisitos

- Python 3.6+
- Módulos padrão do Python (heapq, typing)

## 📝 Estrutura de Arquivos

```
├── produto.py              # Classe Produto
├── astar_recommendation.py # Sistema de recomendação A*
├── teste_sistema.py        # Testes e demonstrações
├── main.py                 # Interface principal
└── README.md              # Documentação
```

## 🎯 Casos de Uso

1. **E-commerce**: Recomendar produtos relacionados
2. **Navegação de catálogo**: Encontrar caminhos entre produtos
3. **Análise de conversão**: Identificar produtos com alta probabilidade
4. **Segmentação**: Agrupar produtos por categoria e performance

## 🚀 Melhorias Futuras

- Implementar grafo direcionado com pesos diferentes
- Adicionar histórico de compras do usuário
- Implementar algoritmos de machine learning
- Interface web com visualização gráfica
- Sistema de cache para otimização
- Métricas de performance e análise de tempo

## 📚 Conceitos Aplicados

- **Algoritmo A***: Busca heurística para encontrar caminhos ótimos
- **Grafos**: Representação de relacionamentos entre produtos
- **Heurísticas**: Funções de estimativa para otimizar busca
- **Sistemas de Recomendação**: Técnicas para sugerir produtos relevantes
- **Programação Orientada a Objetos**: Estrutura modular e reutilizável

---

## 👨‍💻 Desenvolvedor

**Thiago Pantoja**  
*Principal Platform Engineer*

### 📞 Contatos

| Tipo | Informação |
|------|------------|
| **Telefone** | (11) 98801-0667 |
| **WhatsApp** | (92) 98456-1928 |
| **E-mail Corporativo** | thiago.pantoja@easynext.tech |
| **E-mail Consultoria** | thiago.pantoja@easynext.consulting |

### 🏢 Empresa

**EASYNEXT INFORMÁTICA LTDA**  
*Soluções em Tecnologia e Consultoria*

---

*Desenvolvido com ❤️ para demonstrar a aplicação prática do algoritmo A* em sistemas de recomendação de produtos.*

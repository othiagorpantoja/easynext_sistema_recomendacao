"""
Sistema de teste para demonstrar o funcionamento do sistema de recomendação A*.
"""

from produto import Produto
from astar_recommendation import AStarRecommendation


def criar_produtos_exemplo():
    """
    Cria uma lista de produtos de exemplo para testar o sistema.
    
    Returns:
        List[Produto]: Lista de produtos de exemplo
    """
    produtos = [
        # Eletrônicos
        Produto("Smartphone iPhone 15", "Eletrônicos", 0.85),
        Produto("Notebook Dell XPS", "Eletrônicos", 0.78),
        Produto("Tablet Samsung Galaxy", "Eletrônicos", 0.65),
        Produto("Fone Bluetooth Sony", "Eletrônicos", 0.72),
        Produto("Smartwatch Apple Watch", "Eletrônicos", 0.68),
        
        # Roupas
        Produto("Camiseta Nike", "Roupas", 0.45),
        Produto("Tênis Adidas", "Roupas", 0.52),
        Produto("Jaqueta The North Face", "Roupas", 0.38),
        Produto("Calça Jeans Levis", "Roupas", 0.41),
        Produto("Vestido Zara", "Roupas", 0.35),
        
        # Casa e Jardim
        Produto("Aspirador Dyson", "Casa e Jardim", 0.58),
        Produto("Panela Elétrica", "Casa e Jardim", 0.42),
        Produto("Cafeteira Nespresso", "Casa e Jardim", 0.61),
        Produto("Luminária LED", "Casa e Jardim", 0.33),
        Produto("Vaso Decorativo", "Casa e Jardim", 0.28),
        
        # Livros
        Produto("Livro Python Avançado", "Livros", 0.25),
        Produto("Romance Best Seller", "Livros", 0.31),
        Produto("Livro de Receitas", "Livros", 0.22),
        Produto("Biografia Famoso", "Livros", 0.19),
        Produto("Livro Infantil", "Livros", 0.26),
        
        # Esportes
        Produto("Bicicleta Mountain Bike", "Esportes", 0.48),
        Produto("Esteira Elétrica", "Esportes", 0.55),
        Produto("Halteres Ajustáveis", "Esportes", 0.39),
        Produto("Bola de Futebol", "Esportes", 0.44),
        Produto("Roupa de Academia", "Esportes", 0.36)
    ]
    
    return produtos


def testar_sistema_recomendacao():
    """
    Testa o sistema de recomendação com diversos cenários.
    """
    print("=" * 80)
    print("SISTEMA DE RECOMENDAÇÃO DE PRODUTOS - ALGORITMO A*")
    print("=" * 80)
    
    # Cria o sistema de recomendação
    sistema = AStarRecommendation()
    
    # Adiciona produtos de exemplo
    produtos = criar_produtos_exemplo()
    for produto in produtos:
        sistema.adicionar_produto(produto)
    
    print(f"\n✅ Sistema inicializado com {len(produtos)} produtos")
    
    # Exibe estatísticas do sistema
    print("\n📊 ESTATÍSTICAS DO SISTEMA:")
    print("-" * 40)
    stats = sistema.obter_estatisticas()
    for chave, valor in stats.items():
        if isinstance(valor, float):
            print(f"{chave.replace('_', ' ').title()}: {valor:.2f}")
        else:
            print(f"{chave.replace('_', ' ').title()}: {valor}")
    
    # Teste 1: Encontrar melhor caminho entre produtos
    print("\n🔍 TESTE 1: ENCONTRAR MELHOR CAMINHO")
    print("-" * 40)
    
    produto_inicial = produtos[0]  # Smartphone iPhone 15
    produto_destino = produtos[4]  # Smartwatch Apple Watch
    
    print(f"Produto inicial: {produto_inicial}")
    print(f"Produto destino: {produto_destino}")
    
    caminho, custo = sistema.encontrar_melhor_caminho(produto_inicial, produto_destino)
    
    if caminho:
        print(f"\n✅ Caminho encontrado (custo: {custo:.3f}):")
        for i, produto in enumerate(caminho):
            print(f"  {i+1}. {produto}")
    else:
        print("❌ Nenhum caminho encontrado")
    
    # Teste 2: Recomendações baseadas em produto atual
    print("\n🎯 TESTE 2: RECOMENDAÇÕES DE PRODUTOS")
    print("-" * 40)
    
    produto_atual = produtos[1]  # Notebook Dell XPS
    print(f"Produto atual: {produto_atual}")
    
    recomendacoes = sistema.obter_recomendacoes(produto_atual, limite=5)
    
    print(f"\n📋 Top 5 recomendações:")
    for i, (produto, score) in enumerate(recomendacoes, 1):
        print(f"  {i}. {produto.nome} (Score: {score:.3f})")
    
    # Teste 3: Comparação de caminhos entre diferentes produtos
    print("\n🛤️  TESTE 3: COMPARAÇÃO DE CAMINHOS")
    print("-" * 40)
    
    cenarios = [
        (produtos[0], produtos[15]),  # iPhone -> Livro Python
        (produtos[5], produtos[10]),  # Camiseta Nike -> Aspirador Dyson
        (produtos[20], produtos[24]), # Bicicleta -> Roupa Academia
    ]
    
    for i, (inicio, fim) in enumerate(cenarios, 1):
        print(f"\nCenário {i}: {inicio.nome} → {fim.nome}")
        caminho, custo = sistema.encontrar_melhor_caminho(inicio, fim)
        
        if caminho:
            print(f"  Caminho: {len(caminho)} produtos, Custo: {custo:.3f}")
            if len(caminho) <= 4:  # Mostra caminho completo se for curto
                for j, produto in enumerate(caminho):
                    print(f"    {j+1}. {produto.nome}")
        else:
            print("  ❌ Nenhum caminho encontrado")
    
    # Teste 4: Análise de heurística
    print("\n🧠 TESTE 4: ANÁLISE DE HEURÍSTICA")
    print("-" * 40)
    
    print("Produtos com melhor heurística (menor valor = melhor):")
    heuristica_produtos = [(p, sistema.heuristica(p)) for p in produtos[:10]]
    heuristica_produtos.sort(key=lambda x: x[1])
    
    for produto, valor_heuristica in heuristica_produtos:
        print(f"  {produto.nome}: {valor_heuristica:.3f}")
    
    print("\n" + "=" * 80)
    print("TESTE CONCLUÍDO COM SUCESSO! 🎉")
    print("=" * 80)


def demonstrar_algoritmo_astar():
    """
    Demonstra o funcionamento detalhado do algoritmo A*.
    """
    print("\n🔬 DEMONSTRAÇÃO DETALHADA DO ALGORITMO A*")
    print("=" * 60)
    
    sistema = AStarRecommendation()
    
    # Produtos simplificados para demonstração
    produtos_demo = [
        Produto("Produto A", "Categoria 1", 0.9),  # Alta conversão
        Produto("Produto B", "Categoria 1", 0.7),  # Média conversão
        Produto("Produto C", "Categoria 2", 0.5),  # Baixa conversão
        Produto("Produto D", "Categoria 2", 0.8),  # Alta conversão
        Produto("Produto E", "Categoria 1", 0.6),  # Média conversão
    ]
    
    for produto in produtos_demo:
        sistema.adicionar_produto(produto)
    
    print("Produtos no sistema:")
    for produto in produtos_demo:
        print(f"  {produto}")
    
    # Demonstra heurística
    print(f"\nValores de heurística (1 - probabilidade_conversao):")
    for produto in produtos_demo:
        h = sistema.heuristica(produto)
        print(f"  {produto.nome}: {h:.2f}")
    
    # Demonstra custos entre produtos
    print(f"\nCustos entre produtos (diferença de probabilidade + penalidade categoria):")
    for i, produto_a in enumerate(produtos_demo):
        for j, produto_b in enumerate(produtos_demo):
            if i < j:  # Evita duplicatas
                custo = sistema.custo_entre_produtos(produto_a, produto_b)
                print(f"  {produto_a.nome} → {produto_b.nome}: {custo:.3f}")
    
    # Encontra caminho
    inicio = produtos_demo[0]  # Produto A
    fim = produtos_demo[3]     # Produto D
    
    print(f"\nEncontrando caminho: {inicio.nome} → {fim.nome}")
    caminho, custo = sistema.encontrar_melhor_caminho(inicio, fim)
    
    if caminho:
        print(f"Caminho encontrado (custo total: {custo:.3f}):")
        for i, produto in enumerate(caminho):
            print(f"  {i+1}. {produto.nome} (heurística: {sistema.heuristica(produto):.2f})")


if __name__ == "__main__":
    # Executa os testes
    testar_sistema_recomendacao()
    demonstrar_algoritmo_astar()

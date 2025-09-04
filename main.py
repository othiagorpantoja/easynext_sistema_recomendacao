"""
Sistema de Recomendação de Produtos - Algoritmo A*
Arquivo principal para demonstração e uso do sistema.
"""

from produto import Produto
from astar_recommendation import AStarRecommendation
from teste_sistema import criar_produtos_exemplo


def menu_principal():
    """
    Exibe o menu principal do sistema.
    """
    print("\n" + "=" * 60)
    print("🛍️  SISTEMA DE RECOMENDAÇÃO DE PRODUTOS - A*")
    print("=" * 60)
    print("1. Executar demonstração completa")
    print("2. Encontrar melhor caminho entre produtos")
    print("3. Obter recomendações para um produto")
    print("4. Adicionar novo produto")
    print("5. Listar todos os produtos")
    print("6. Ver estatísticas do sistema")
    print("7. Sair")
    print("-" * 60)


def executar_demonstracao():
    """
    Executa a demonstração completa do sistema.
    """
    from teste_sistema import testar_sistema_recomendacao, demonstrar_algoritmo_astar
    
    print("\n🚀 Executando demonstração completa...")
    testar_sistema_recomendacao()
    demonstrar_algoritmo_astar()


def encontrar_caminho_interativo(sistema):
    """
    Permite ao usuário encontrar caminhos entre produtos de forma interativa.
    """
    print("\n🔍 ENCONTRAR MELHOR CAMINHO")
    print("-" * 30)
    
    produtos = sistema.listar_produtos()
    if len(produtos) < 2:
        print("❌ É necessário ter pelo menos 2 produtos no sistema.")
        return
    
    print("Produtos disponíveis:")
    for i, produto in enumerate(produtos, 1):
        print(f"  {i}. {produto.nome} ({produto.categoria})")
    
    try:
        print("\nSelecione o produto inicial:")
        idx_inicial = int(input("Digite o número: ")) - 1
        produto_inicial = produtos[idx_inicial]
        
        print("\nSelecione o produto destino:")
        idx_destino = int(input("Digite o número: ")) - 1
        produto_destino = produtos[idx_destino]
        
        print(f"\n🔍 Procurando caminho: {produto_inicial.nome} → {produto_destino.nome}")
        
        caminho, custo = sistema.encontrar_melhor_caminho(produto_inicial, produto_destino)
        
        if caminho:
            print(f"\n✅ Caminho encontrado (custo: {custo:.3f}):")
            for i, produto in enumerate(caminho):
                print(f"  {i+1}. {produto.nome} (conversão: {produto.probabilidade_conversao:.2f})")
        else:
            print("❌ Nenhum caminho encontrado")
            
    except (ValueError, IndexError):
        print("❌ Entrada inválida. Tente novamente.")


def obter_recomendacoes_interativo(sistema):
    """
    Permite ao usuário obter recomendações de forma interativa.
    """
    print("\n🎯 RECOMENDAÇÕES DE PRODUTOS")
    print("-" * 30)
    
    produtos = sistema.listar_produtos()
    if not produtos:
        print("❌ Não há produtos no sistema.")
        return
    
    print("Produtos disponíveis:")
    for i, produto in enumerate(produtos, 1):
        print(f"  {i}. {produto.nome} ({produto.categoria})")
    
    try:
        print("\nSelecione o produto atual:")
        idx = int(input("Digite o número: ")) - 1
        produto_atual = produtos[idx]
        
        print(f"\n📋 Recomendações para: {produto_atual.nome}")
        
        recomendacoes = sistema.obter_recomendacoes(produto_atual, limite=5)
        
        if recomendacoes:
            print("\nTop 5 recomendações:")
            for i, (produto, score) in enumerate(recomendacoes, 1):
                print(f"  {i}. {produto.nome}")
                print(f"     Categoria: {produto.categoria}")
                print(f"     Score: {score:.3f}")
                print(f"     Prob. Conversão: {produto.probabilidade_conversao:.2f}")
                print()
        else:
            print("❌ Nenhuma recomendação disponível")
            
    except (ValueError, IndexError):
        print("❌ Entrada inválida. Tente novamente.")


def adicionar_produto_interativo(sistema):
    """
    Permite ao usuário adicionar um novo produto de forma interativa.
    """
    print("\n➕ ADICIONAR NOVO PRODUTO")
    print("-" * 30)
    
    try:
        nome = input("Nome do produto: ").strip()
        if not nome:
            print("❌ Nome não pode estar vazio.")
            return
        
        categoria = input("Categoria: ").strip()
        if not categoria:
            print("❌ Categoria não pode estar vazia.")
            return
        
        probabilidade_str = input("Probabilidade de conversão (0.0 a 1.0): ").strip()
        probabilidade = float(probabilidade_str)
        
        if not 0.0 <= probabilidade <= 1.0:
            print("❌ Probabilidade deve estar entre 0.0 e 1.0.")
            return
        
        produto = Produto(nome, categoria, probabilidade)
        sistema.adicionar_produto(produto)
        
        print(f"✅ Produto '{nome}' adicionado com sucesso!")
        
    except ValueError:
        print("❌ Entrada inválida. Tente novamente.")


def listar_produtos(sistema):
    """
    Lista todos os produtos do sistema.
    """
    print("\n📋 LISTA DE PRODUTOS")
    print("-" * 30)
    
    produtos = sistema.listar_produtos()
    
    if not produtos:
        print("❌ Nenhum produto cadastrado.")
        return
    
    print(f"Total de produtos: {len(produtos)}")
    print()
    
    # Agrupa por categoria
    categorias = {}
    for produto in produtos:
        if produto.categoria not in categorias:
            categorias[produto.categoria] = []
        categorias[produto.categoria].append(produto)
    
    for categoria, produtos_cat in categorias.items():
        print(f"📂 {categoria} ({len(produtos_cat)} produtos):")
        for produto in sorted(produtos_cat, key=lambda p: p.probabilidade_conversao, reverse=True):
            print(f"  • {produto.nome} (conversão: {produto.probabilidade_conversao:.2f})")
        print()


def ver_estatisticas(sistema):
    """
    Exibe estatísticas do sistema.
    """
    print("\n📊 ESTATÍSTICAS DO SISTEMA")
    print("-" * 30)
    
    stats = sistema.obter_estatisticas()
    
    if stats["total_produtos"] == 0:
        print("❌ Nenhum produto cadastrado.")
        return
    
    print(f"Total de produtos: {stats['total_produtos']}")
    print(f"Probabilidade média: {stats['probabilidade_media']:.3f}")
    print(f"Probabilidade máxima: {stats['probabilidade_maxima']:.3f}")
    print(f"Probabilidade mínima: {stats['probabilidade_minima']:.3f}")
    print(f"Categorias únicas: {stats['categorias_unicas']}")
    print(f"Categorias: {', '.join(stats['categorias'])}")


def main():
    """
    Função principal do programa.
    """
    # Inicializa o sistema com produtos de exemplo
    sistema = AStarRecommendation()
    produtos_exemplo = criar_produtos_exemplo()
    
    for produto in produtos_exemplo:
        sistema.adicionar_produto(produto)
    
    print("🎉 Sistema inicializado com produtos de exemplo!")
    
    while True:
        menu_principal()
        
        try:
            opcao = input("\nEscolha uma opção (1-7): ").strip()
            
            if opcao == "1":
                executar_demonstracao()
            elif opcao == "2":
                encontrar_caminho_interativo(sistema)
            elif opcao == "3":
                obter_recomendacoes_interativo(sistema)
            elif opcao == "4":
                adicionar_produto_interativo(sistema)
            elif opcao == "5":
                listar_produtos(sistema)
            elif opcao == "6":
                ver_estatisticas(sistema)
            elif opcao == "7":
                print("\n👋 Obrigado por usar o Sistema de Recomendação!")
                break
            else:
                print("❌ Opção inválida. Tente novamente.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()

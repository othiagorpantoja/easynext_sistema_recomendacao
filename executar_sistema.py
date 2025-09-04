#!/usr/bin/env python3
"""
Script para executar o sistema de recomendação de produtos.
Execute este arquivo para ver o sistema funcionando!
"""

def main():
    print("🚀 INICIANDO SISTEMA DE RECOMENDAÇÃO DE PRODUTOS - ALGORITMO A*")
    print("=" * 80)
    
    try:
        # Importa as classes
        from produto import Produto
        from astar_recommendation import AStarRecommendation
        
        print("✅ Módulos importados com sucesso!")
        
        # Cria o sistema
        sistema = AStarRecommendation()
        print("✅ Sistema de recomendação criado!")
        
        # Adiciona produtos de exemplo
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
            
            # Casa e Jardim
            Produto("Aspirador Dyson", "Casa e Jardim", 0.58),
            Produto("Cafeteira Nespresso", "Casa e Jardim", 0.61),
            
            # Livros
            Produto("Livro Python Avançado", "Livros", 0.25),
            Produto("Romance Best Seller", "Livros", 0.31),
            
            # Esportes
            Produto("Bicicleta Mountain Bike", "Esportes", 0.48),
            Produto("Esteira Elétrica", "Esportes", 0.55),
        ]
        
        for produto in produtos:
            sistema.adicionar_produto(produto)
        
        print(f"✅ {len(produtos)} produtos adicionados ao sistema!")
        
        # Exibe estatísticas
        print("\n📊 ESTATÍSTICAS DO SISTEMA:")
        print("-" * 40)
        stats = sistema.obter_estatisticas()
        for chave, valor in stats.items():
            if isinstance(valor, float):
                print(f"{chave.replace('_', ' ').title()}: {valor:.2f}")
            else:
                print(f"{chave.replace('_', ' ').title()}: {valor}")
        
        # Teste 1: Encontrar melhor caminho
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
        
        # Teste 2: Recomendações
        print("\n🎯 TESTE 2: RECOMENDAÇÕES DE PRODUTOS")
        print("-" * 40)
        
        produto_atual = produtos[1]  # Notebook Dell XPS
        print(f"Produto atual: {produto_atual}")
        
        recomendacoes = sistema.obter_recomendacoes(produto_atual, limite=5)
        
        print(f"\n📋 Top 5 recomendações:")
        for i, (produto, score) in enumerate(recomendacoes, 1):
            print(f"  {i}. {produto.nome} (Score: {score:.3f})")
        
        # Teste 3: Análise de heurística
        print("\n🧠 TESTE 3: ANÁLISE DE HEURÍSTICA")
        print("-" * 40)
        
        print("Produtos com melhor heurística (menor valor = melhor):")
        heuristica_produtos = [(p, sistema.heuristica(p)) for p in produtos[:8]]
        heuristica_produtos.sort(key=lambda x: x[1])
        
        for produto, valor_heuristica in heuristica_produtos:
            print(f"  {produto.nome}: {valor_heuristica:.3f}")
        
        print("\n" + "=" * 80)
        print("🎉 SISTEMA EXECUTADO COM SUCESSO!")
        print("=" * 80)
        
        # Menu interativo simples
        print("\n🎮 MENU INTERATIVO:")
        print("1. Encontrar caminho entre produtos")
        print("2. Obter recomendações")
        print("3. Ver todos os produtos")
        print("4. Sair")
        
        while True:
            try:
                opcao = input("\nEscolha uma opção (1-4): ").strip()
                
                if opcao == "1":
                    print("\nProdutos disponíveis:")
                    for i, produto in enumerate(produtos, 1):
                        print(f"  {i}. {produto.nome}")
                    
                    idx1 = int(input("Produto inicial (número): ")) - 1
                    idx2 = int(input("Produto destino (número): ")) - 1
                    
                    if 0 <= idx1 < len(produtos) and 0 <= idx2 < len(produtos):
                        caminho, custo = sistema.encontrar_melhor_caminho(produtos[idx1], produtos[idx2])
                        if caminho:
                            print(f"\n✅ Caminho encontrado (custo: {custo:.3f}):")
                            for i, produto in enumerate(caminho):
                                print(f"  {i+1}. {produto.nome}")
                        else:
                            print("❌ Nenhum caminho encontrado")
                    else:
                        print("❌ Números inválidos")
                
                elif opcao == "2":
                    print("\nProdutos disponíveis:")
                    for i, produto in enumerate(produtos, 1):
                        print(f"  {i}. {produto.nome}")
                    
                    idx = int(input("Produto atual (número): ")) - 1
                    
                    if 0 <= idx < len(produtos):
                        recomendacoes = sistema.obter_recomendacoes(produtos[idx], limite=3)
                        print(f"\n📋 Recomendações para {produtos[idx].nome}:")
                        for i, (produto, score) in enumerate(recomendacoes, 1):
                            print(f"  {i}. {produto.nome} (Score: {score:.3f})")
                    else:
                        print("❌ Número inválido")
                
                elif opcao == "3":
                    print("\n📋 TODOS OS PRODUTOS:")
                    for i, produto in enumerate(produtos, 1):
                        print(f"  {i}. {produto}")
                
                elif opcao == "4":
                    print("\n👋 Obrigado por usar o sistema!")
                    break
                
                else:
                    print("❌ Opção inválida")
                    
            except (ValueError, KeyboardInterrupt):
                print("\n👋 Saindo...")
                break
            except Exception as e:
                print(f"❌ Erro: {e}")
        
    except ImportError as e:
        print(f"❌ Erro ao importar módulos: {e}")
        print("Certifique-se de que os arquivos produto.py e astar_recommendation.py estão no mesmo diretório.")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()

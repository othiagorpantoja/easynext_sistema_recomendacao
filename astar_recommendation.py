"""
Sistema de recomendação de produtos utilizando algoritmo A*.
Implementa um grafo simplificado onde cada produto se conecta a todos os outros.
"""

import heapq
from typing import List, Dict, Tuple, Optional, Set
from produto import Produto


class AStarRecommendation:
    def __init__(self):
        """
        Inicializa o sistema de recomendação.
        """
        self.produtos: List[Produto] = []
        self.grafo: Dict[Produto, List[Produto]] = {}
    
    def adicionar_produto(self, produto: Produto) -> None:
        """
        Adiciona um produto ao sistema de recomendação.
        
        Args:
            produto (Produto): Produto a ser adicionado
        """
        if produto not in self.produtos:
            self.produtos.append(produto)
            self._atualizar_grafo()
    
    def _atualizar_grafo(self) -> None:
        """
        Atualiza o grafo simplificado onde cada produto se conecta a todos os outros.
        """
        self.grafo = {}
        for produto in self.produtos:
            # Cada produto se conecta a todos os outros produtos
            self.grafo[produto] = [p for p in self.produtos if p != produto]
    
    def heuristica(self, produto: Produto) -> float:
        """
        Função de heurística baseada na probabilidade de conversão.
        Quanto maior a probabilidade, melhor (menor valor heurístico).
        
        Args:
            produto (Produto): Produto para calcular a heurística
            
        Returns:
            float: Valor heurístico (inverso da probabilidade de conversão)
        """
        # Retorna o inverso da probabilidade de conversão
        # Quanto maior a probabilidade, menor o valor heurístico
        return 1.0 - produto.probabilidade_conversao
    
    def custo_entre_produtos(self, produto_a: Produto, produto_b: Produto) -> float:
        """
        Calcula o custo de transição entre dois produtos.
        O custo é baseado na diferença de probabilidade de conversão.
        
        Args:
            produto_a (Produto): Produto origem
            produto_b (Produto): Produto destino
            
        Returns:
            float: Custo de transição
        """
        # Custo baseado na diferença de probabilidade de conversão
        diferenca = abs(produto_a.probabilidade_conversao - produto_b.probabilidade_conversao)
        
        # Penalidade adicional se os produtos são de categorias diferentes
        penalidade_categoria = 0.1 if produto_a.categoria != produto_b.categoria else 0.0
        
        return diferenca + penalidade_categoria
    
    def encontrar_melhor_caminho(self, produto_inicial: Produto, produto_destino: Produto) -> Tuple[List[Produto], float]:
        """
        Encontra o melhor caminho entre dois produtos usando o algoritmo A*.
        
        Args:
            produto_inicial (Produto): Produto de partida
            produto_destino (Produto): Produto de destino
            
        Returns:
            Tuple[List[Produto], float]: Caminho encontrado e custo total
        """
        if produto_inicial not in self.produtos or produto_destino not in self.produtos:
            raise ValueError("Produtos devem estar cadastrados no sistema")
        
        if produto_inicial == produto_destino:
            return [produto_inicial], 0.0
        
        # Estruturas para o algoritmo A*
        fila_prioridade = []  # (f_score, contador, produto)
        contador = 0
        heapq.heappush(fila_prioridade, (0, contador, produto_inicial))
        contador += 1
        
        veio_de: Dict[Produto, Produto] = {}
        g_score: Dict[Produto, float] = {produto_inicial: 0}
        f_score: Dict[Produto, float] = {produto_inicial: self.heuristica(produto_inicial)}
        
        conjunto_aberto: Set[Produto] = {produto_inicial}
        conjunto_fechado: Set[Produto] = set()
        
        while fila_prioridade:
            # Remove o produto com menor f_score da fila
            _, _, produto_atual = heapq.heappop(fila_prioridade)
            
            if produto_atual not in conjunto_aberto:
                continue
            
            conjunto_aberto.remove(produto_atual)
            conjunto_fechado.add(produto_atual)
            
            # Verifica se chegou ao destino
            if produto_atual == produto_destino:
                return self._reconstruir_caminho(veio_de, produto_destino), g_score[produto_destino]
            
            # Explora os vizinhos
            for vizinho in self.grafo.get(produto_atual, []):
                if vizinho in conjunto_fechado:
                    continue
                
                # Calcula o custo do caminho até o vizinho
                custo_tentativo = g_score[produto_atual] + self.custo_entre_produtos(produto_atual, vizinho)
                
                if vizinho not in g_score or custo_tentativo < g_score[vizinho]:
                    # Este caminho para o vizinho é melhor
                    veio_de[vizinho] = produto_atual
                    g_score[vizinho] = custo_tentativo
                    f_score[vizinho] = g_score[vizinho] + self.heuristica(vizinho)
                    
                    if vizinho not in conjunto_aberto:
                        conjunto_aberto.add(vizinho)
                        heapq.heappush(fila_prioridade, (f_score[vizinho], contador, vizinho))
                        contador += 1
        
        # Se chegou aqui, não há caminho
        return [], float('inf')
    
    def _reconstruir_caminho(self, veio_de: Dict[Produto, Produto], produto_destino: Produto) -> List[Produto]:
        """
        Reconstrói o caminho a partir do dicionário de predecessores.
        
        Args:
            veio_de (Dict[Produto, Produto]): Dicionário de predecessores
            produto_destino (Produto): Produto de destino
            
        Returns:
            List[Produto]: Caminho reconstruído
        """
        caminho = []
        produto_atual = produto_destino
        
        while produto_atual is not None:
            caminho.append(produto_atual)
            produto_atual = veio_de.get(produto_atual)
        
        caminho.reverse()
        return caminho
    
    def obter_recomendacoes(self, produto_atual: Produto, limite: int = 5) -> List[Tuple[Produto, float]]:
        """
        Obtém recomendações de produtos baseadas na probabilidade de conversão.
        
        Args:
            produto_atual (Produto): Produto atual do usuário
            limite (int): Número máximo de recomendações
            
        Returns:
            List[Tuple[Produto, float]]: Lista de produtos recomendados com scores
        """
        if produto_atual not in self.produtos:
            return []
        
        # Calcula score para cada produto (exceto o atual)
        scores = []
        for produto in self.produtos:
            if produto != produto_atual:
                # Score baseado na probabilidade de conversão e similaridade de categoria
                score = produto.probabilidade_conversao
                if produto.categoria == produto_atual.categoria:
                    score *= 1.2  # Bonus para mesma categoria
                
                scores.append((produto, score))
        
        # Ordena por score (maior primeiro) e retorna os melhores
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:limite]
    
    def listar_produtos(self) -> List[Produto]:
        """
        Retorna lista de todos os produtos cadastrados.
        
        Returns:
            List[Produto]: Lista de produtos
        """
        return self.produtos.copy()
    
    def obter_estatisticas(self) -> Dict:
        """
        Retorna estatísticas do sistema de recomendação.
        
        Returns:
            Dict: Estatísticas do sistema
        """
        if not self.produtos:
            return {"total_produtos": 0}
        
        probabilidades = [p.probabilidade_conversao for p in self.produtos]
        categorias = [p.categoria for p in self.produtos]
        
        return {
            "total_produtos": len(self.produtos),
            "probabilidade_media": sum(probabilidades) / len(probabilidades),
            "probabilidade_maxima": max(probabilidades),
            "probabilidade_minima": min(probabilidades),
            "categorias_unicas": len(set(categorias)),
            "categorias": list(set(categorias))
        }

"""
Classe Produto para representar produtos em um sistema de recomendação.
Cada produto possui nome, categoria e probabilidade de conversão.
"""

class Produto:
    def __init__(self, nome: str, categoria: str, probabilidade_conversao: float):
        """
        Inicializa um produto.
        
        Args:
            nome (str): Nome do produto
            categoria (str): Categoria do produto
            probabilidade_conversao (float): Probabilidade de conversão (0.0 a 1.0)
        """
        if not 0.0 <= probabilidade_conversao <= 1.0:
            raise ValueError("A probabilidade de conversão deve estar entre 0.0 e 1.0")
        
        self.nome = nome
        self.categoria = categoria
        self.probabilidade_conversao = probabilidade_conversao
    
    def __str__(self):
        return f"Produto(nome='{self.nome}', categoria='{self.categoria}', conversao={self.probabilidade_conversao:.2f})"
    
    def __repr__(self):
        return self.__str__()
    
    def __eq__(self, other):
        if not isinstance(other, Produto):
            return False
        return self.nome == other.nome and self.categoria == other.categoria
    
    def __hash__(self):
        return hash((self.nome, self.categoria))

from typing import Dict, Any, List, Tuple, Optional
import json

class Graph:
    def __init__(self, directed: bool = False):
        """
        Cria um grafo.
        Se directed=False → grafo não direcionado (arestas nos dois sentidos).
        Se directed=True → grafo direcionado.
        """
        self.directed = directed
        # Estrutura principal: dicionário de adjacência
        # Exemplo: {"A": {"B": 5, "C": 3}, "B": {"A": 5}, ...}
        self.adjacency: Dict[str, Dict[str, float]] = {}

    def add_vertex(self, v: str) -> None:
        """Adiciona um vértice ao grafo, se ainda não existir."""
        if v not in self.adjacency:
            self.adjacency[v] = {}

    def add_edge(self, a: str, b: str, weight: float = 1.0) -> None:
        """
        Adiciona uma aresta entre A e B com peso.
        Em grafos não direcionados, insere A->B e B->A.
        """
        self.add_vertex(a)
        self.add_vertex(b)
        self.adjacency[a][b] = weight

        # Se o grafo não é direcionado, cria a aresta inversa também
        if not self.directed:
            self.adjacency[b][a] = weight

    def remove_edge(self, a: str, b: str) -> bool:
        """
        Remove a aresta entre A e B.
        Em grafos não direcionados, remove também B->A.
        Retorna True se removeu, False caso contrário.
        """
        if a in self.adjacency and b in self.adjacency[a]:
            del self.adjacency[a][b]

            if not self.directed and b in self.adjacency and a in self.adjacency[b]:
                del self.adjacency[b][a]

            return True

        return False

    def remove_vertex(self, v: str) -> bool:
        """
        Remove um vértice do grafo e todas as arestas associadas a ele.
        """
        if v not in self.adjacency:
            return False

        # Remove v da lista de vizinhos de outros vértices
        for u in list(self.adjacency.keys()):
            if v in self.adjacency[u]:
                del self.adjacency[u][v]

        # Remove o vértice da estrutura principal
        del self.adjacency[v]
        return True

    def vertices(self) -> List[str]:
        """Retorna todos os vértices do grafo como lista."""
        return list(self.adjacency.keys())

    def edges(self) -> List[Tuple[str, str, float]]:
        """
        Retorna todas as arestas do grafo no formato:
        (origem, destino, peso)
        """
        out = []
        for u, nbrs in self.adjacency.items():
            for v, w in nbrs.items():
                out.append((u, v, w))
        return out

    def display(self) -> str:
        """
        Retorna uma representação textual do grafo.
        Exemplo:
        A -> B(w=5), C(w=3)
        """
        lines = []
        lines.append(f"Directed: {self.directed}")
        for v in sorted(self.adjacency.keys()):
            nbrs = ", ".join(f"{u}(w={w})" for u, w in self.adjacency[v].items())
            lines.append(f"{v} -> {nbrs}")
        return "\n".join(lines)

    def to_dict(self) -> Dict[str, Any]:
        """Converte o grafo em dicionário (útil para salvar)."""
        return {"directed": self.directed, "adjacency": self.adjacency}

    def to_json(self) -> str:
        """Serializa o grafo para JSON formatado."""
        return json.dumps(self.to_dict(), indent=2)

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> 'Graph':
        """Cria um grafo a partir de um dicionário."""
        g = Graph(d.get("directed", False))
        g.adjacency = d.get("adjacency", {})
        return g

    @staticmethod
    def from_json(s: str) -> 'Graph':
        """Cria um grafo a partir de uma string JSON."""
        return Graph.from_dict(json.loads(s))


if __name__ == "__main__":
    # Exemplo de uso: grafo de cidades
    g = Graph(directed=False)
    g.add_edge("A", "B", 5.0)
    g.add_edge("A", "C", 3.0)
    g.add_edge("B", "C", 2.0)
    g.add_edge("C", "D", 4.0)

    print("--- Grafo de exemplo (cidades) ---")
    print(g.display())


from custom_queue import LinkedQueue


class GraphMatrix:
    def __init__(self, vertices, directed=False):
        self.vertices = vertices
        self.directed = directed
        self.matrix = [[0] * vertices for _ in range(vertices)]

    def _validate_vertex(self, vertex):
        if vertex < 0 or vertex >= self.vertices:
            raise ValueError("Vertex tidak valid")

    def add_edge(self, source, destination):
        self._validate_vertex(source)
        self._validate_vertex(destination)

        self.matrix[source][destination] = 1

        if not self.directed:
            self.matrix[destination][source] = 1

    def remove_edge(self, source, destination):
        self._validate_vertex(source)
        self._validate_vertex(destination)

        self.matrix[source][destination] = 0

        if not self.directed:
            self.matrix[destination][source] = 0

    def is_adjacent(self, source, destination):
        self._validate_vertex(source)
        self._validate_vertex(destination)
        return self.matrix[source][destination] == 1

    def display(self):
        for row in self.matrix:
            print(row)


class GraphList:
    def __init__(self):
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, source, destination):
        self.add_vertex(source)
        self.add_vertex(destination)

        if destination not in self.adjacency_list[source]:
            self.adjacency_list[source].append(destination)

        if source not in self.adjacency_list[destination]:
            self.adjacency_list[destination].append(source)

    def bfs(self, start):
        if start not in self.adjacency_list:
            raise ValueError("Vertex tidak ditemukan")

        visited = {start}
        queue = LinkedQueue()
        queue.enqueue(start)
        result = []

        while not queue.is_empty():
            vertex = queue.dequeue()
            result.append(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    def dfs(self, start):
        if start not in self.adjacency_list:
            raise ValueError("Vertex tidak ditemukan")

        visited = set()
        result = []

        def visit(vertex):
            visited.add(vertex)
            result.append(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visit(neighbor)

        visit(start)
        return result

    def has_cycle_undirected(self):
        visited = set()

        def check(vertex, parent):
            visited.add(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    if check(neighbor, vertex):
                        return True
                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adjacency_list:
            if vertex not in visited:
                if check(vertex, None):
                    return True

        return False

    def shortest_path_bfs(self, start, goal):
        if start not in self.adjacency_list:
            raise ValueError("Vertex awal tidak ditemukan")

        if goal not in self.adjacency_list:
            raise ValueError("Vertex tujuan tidak ditemukan")

        queue = LinkedQueue()
        queue.enqueue([start])
        visited = {start}

        while not queue.is_empty():
            path = queue.dequeue()
            vertex = path[-1]

            if vertex == goal:
                return path

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(path + [neighbor])

        return None


if __name__ == "__main__":
    print("=== TUGAS 1: GRAPH MATRIX ===")

    graph_matrix = GraphMatrix(5)
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]

    for source, destination in edges:
        graph_matrix.add_edge(source, destination)

    graph_matrix.display()

    print("\n=== TUGAS 2: BFS DAN DFS ===")

    graph = GraphList()

    city_edges = [
        ("Malang", "Surabaya"),
        ("Malang", "Blitar"),
        ("Surabaya", "Gresik"),
        ("Surabaya", "Mojokerto"),
        ("Blitar", "Kediri"),
        ("Mojokerto", "Kediri")
    ]

    for source, destination in city_edges:
        graph.add_edge(source, destination)

    print("BFS:", graph.bfs("Malang"))
    print("DFS:", graph.dfs("Malang"))

    print("\n=== TUGAS 3 ===")
    print("Memiliki siklus:", graph.has_cycle_undirected())
    print("Jalur terpendek:", graph.shortest_path_bfs("Malang", "Kediri"))

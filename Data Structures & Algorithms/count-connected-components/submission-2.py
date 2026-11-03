class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        
        graph = {i: [] for i in range(n)}

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()

        
        def bfs(start):
            queue = deque([start])
            visited.add(start)

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

        
        components = 0

        for node in range(n):
            if node not in visited:
                components += 1
                bfs(node)

        return components

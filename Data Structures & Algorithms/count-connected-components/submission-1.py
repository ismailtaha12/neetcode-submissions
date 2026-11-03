class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {}

        for node in range(n):
            graph[node] = []

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()

        def bfs(node):
            q = deque([node])
            while q:
                curr = q.popleft()
                for nei in graph[curr]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append(nei)

        res = 0
        for node in range(n):
            if node not in visited:
                bfs(node)
                res += 1
        return res

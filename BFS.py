from collections import deque

#BFS는 간선의 비용이 모두 같을 때 최단 경로를 찾을 수 있는 알고리즘

def bfs(graph, start, visited):

    queue = deque([start])

    visited[start] = True

    while queue:
        v = queue.popleft()
        print(v, end=' ')

        for i in graph[v]:
            if not visited[i]:
                queue.append(i)
                visited[i] = True

graph = [
    [],
    [2, 3, 8],
    [1, 7],
    [1, 4 ,5],
    [3, 5],
    [3, 4],
    [7],
    [2, 6 ,8],
    [1, 7],
]

visited = [False] * 9

bfs(graph, 1, visited)


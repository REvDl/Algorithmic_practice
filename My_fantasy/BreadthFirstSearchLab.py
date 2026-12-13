from collections import deque



def generate_graph(vertices: list[int], edges: list[tuple[int, int]]):
    graph: dict[int, list[int]] = {v: [] for v in vertices}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


def bfs(graph, start: int):
    queue = deque([start])
    visited = {start}
    dist = {start: 0}
    parent = {start: None}
    while queue:
        curr = queue.popleft()
        for neighbor in graph[curr]:
            if neighbor not in visited:
                visited.add(neighbor)
                dist[neighbor] = dist[curr] + 1
                parent[neighbor] = curr
                queue.append(neighbor)
    return list(dist.keys()), dist, parent


def reconstruct_bfs_path(parent: dict[int, int | None], end: int) -> list[int]:
    if end not in parent:
        return []
    path = []
    curr: int | None = end
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


def get_maze_shortest_distance(grid: list[list[str]], start_r: int, start_c: int) -> int:
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue = deque([(start_r, start_c, 0)])
    visited = {(start_r, start_c)}
    while queue:
        r,c, steps = queue.popleft()
        if grid[r][c] == 'F':
            return steps
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] != '#':
                visited.add((nr, nc))
                queue.append((nr, nc, steps + 1))
    return -1



vertices = [1, 2, 3, 4, 5, 6, 7, 8]
edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (7, 8)]
graph = generate_graph(vertices, edges)

order, dist, parent = bfs(graph, 1)
print(f"  Порядок обходу: {order}\n")

print("  Відстані від вершини 1:")
for v in vertices:
    status = dist[v] if v in dist else "шляху немає"
    print(f"    до {v}: {status}")
print(f"  Найкоротший шлях 1 -> 6: {reconstruct_bfs_path(parent, 6)}\n")

grid = [
    ["S", ".", ".", "#", ".", ".", "."],
    ["#", "#", ".", "#", ".", "#", "."],
    [".", ".", ".", ".", ".", "#", "."],
    [".", "#", "#", "#", ".", ".", "."],
    [".", ".", ".", "#", "#", "#", "F"],
]
print(f"  Найкоротший шлях у лабіринті: {get_maze_shortest_distance(grid, 0, 0)}")

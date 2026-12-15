# problem 1 
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        # start your solution
        visited = set([0])
        stack = [0]
        
        while stack:
            curr = stack.pop()
            for key in rooms[curr]:
                if key not in visited:
                    visited.add(key)
                    stack.append(key)
                    
        return len(visited) == len(rooms)
        # end your solution

def main():
    n = int(input())
    rooms = []
    for _ in range(n):
        line = list(map(int, input().split()))
        k = line[0]
        keys = line[1:k+1] if k > 0 else []
        rooms.append(keys)

    sol = Solution()
    print("true" if sol.canVisitAllRooms(rooms) else "false")

if __name__ == "__main__":
    main()

# problem 2 

from collections import defaultdict

class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        # start your solution
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        visited = [False] * n
        components = 0
        
        for i in range(n):
            if not visited[i]:
                components += 1
                stack = [i]
                visited[i] = True
                while stack:
                    curr = stack.pop()
                    for neighbor in adj[curr]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            stack.append(neighbor)
                            
        return components
        # end your solution

def main():
    n, e = map(int, input().split())
    edges = []
    for _ in range(e):
        u, v = map(int, input().split())
        edges.append([u, v])

    sol = Solution()
    print(sol.countComponents(n, edges))

if __name__ == "__main__":
    main()

# problem 3 


class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        # start your solution
        perimeter = 0
        rows = len(grid)
        cols = len(grid[0])
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    perimeter += 4
                    if r > 0 and grid[r - 1][c] == 1:
                        perimeter -= 2
                    if c > 0 and grid[r][c - 1] == 1:
                        perimeter -= 2
                        
        return perimeter
        # end your solution

def main():
    m, n = map(int, input().split())
    grid = []
    for _ in range(m):
        row = list(map(int, input().split()))
        grid.append(row)

    sol = Solution()
    print(sol.islandPerimeter(grid))

if __name__ == "__main__":
    main()

# problem 4 

from collections import defaultdict, deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # start your solution
        if source == destination:
            return True
            
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        visited = [False] * n
        queue = deque([source])
        visited[source] = True
        
        while queue:
            curr = queue.popleft()
            if curr == destination:
                return True
            for neighbor in adj[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
                    
        return False
        # end your solution

def main():
    n, e = map(int, input().split())
    edges = []
    for _ in range(e):
        u, v = map(int, input().split())
        edges.append([u, v])
    source, destination = map(int, input().split())

    sol = Solution()
    print("true" if sol.validPath(n, edges, source, destination) else "false")

if __name__ == "__main__":
    main()


# problem 5 


import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    v = int(input_data[0])
    total_ones = 0
    idx = 1
    
    for _ in range(v):
        for _ in range(v):
            if input_data[idx] == '1':
                total_ones += 1
            idx += 1
            
    print(total_ones // 2)

if __name__ == "__main__":
    main()



# problem 6 


import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    v = int(input_data[0])
    e = int(input_data[1])
    
    idx = 2
    has_self_loop = False
    
    for _ in range(e):
        u = int(input_data[idx])
        w = int(input_data[idx + 1])
        if u == w:
            has_self_loop = True
        idx += 2
        
    print("true" if has_self_loop else "false")

if __name__ == "__main__":
    main()


# problem 7 


class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, newColor: int) -> list[list[int]]:
        # start your solution
        orig_color = image[sr][sc]
        if orig_color == newColor:
            return image
        
        m, n = len(image), len(image[0])
        stack = [(sr, sc)]
        image[sr][sc] = newColor
        
        while stack:
            r, c = stack.pop()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and image[nr][nc] == orig_color:
                    image[nr][nc] = newColor
                    stack.append((nr, nc))
                    
        return image
        # end your solution

def main():
    m, n = map(int, input().split())
    image = []
    for _ in range(m):
        row = list(map(int, input().split()))
        image.append(row)
    sr, sc, newColor = map(int, input().split())

    sol = Solution()
    result = sol.floodFill(image, sr, sc, newColor)

    for row in result:
        print(" ".join(map(str, row)))

if __name__ == "__main__":
    main()


# problem 8 


class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        # start your solution
        score = [0] * (n + 1)
        
        for a, b in trust:
            score[a] -= 1
            score[b] += 1
            
        for i in range(1, n + 1):
            if score[i] == n - 1:
                return i
                
        return -1
        # end your solution

def main():
    n, t = map(int, input().split())
    trust = []
    for _ in range(t):
        a, b = map(int, input().split())
        trust.append([a, b])

    sol = Solution()
    print(sol.findJudge(n, trust))

if __name__ == "__main__":
    main()


# problem 9

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        # start your solution
        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    count += 1
                    stack = [(r, c)]
                    grid[r][c] = '0'

                    while stack:
                        cr, cc = stack.pop()

                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = cr + dr, cc + dc

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                                grid[nr][nc] = '0'
                                stack.append((nr, nc))

        return count
        # end your solution

def main():
    m, n = map(int, input().split())
    grid = []
    for _ in range(m):
        row = list(input().strip())
        grid.append(row)

    sol = Solution()
    print(sol.numIslands(grid))

if __name__ == "__main__":
    main()


# problem 10

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # start your solution
        adj = [[] for _ in range(numCourses)]

        for course, pre in prerequisites:
            adj[pre].append(course)

        visited = [0] * numCourses

        def dfs(course):
            if visited[course] == 1:
                return False

            if visited[course] == 2:
                return True

            visited[course] = 1

            for next_course in adj[course]:
                if not dfs(next_course):
                    return False

            visited[course] = 2
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
        # end your solution

def main():
    n, p = map(int, input().split())
    prerequisites = []
    for _ in range(p):
        a, b = map(int, input().split())
        prerequisites.append([a, b])

    sol = Solution()
    print("true" if sol.canFinish(n, prerequisites) else "false")

if __name__ == "__main__":
    main()


# problem 11

from collections import deque

class Solution:
    def minutesToRot(self, grid: list[list[int]]) -> int:
        # start your solution
        rows = len(grid)
        cols = len(grid[0])

        queue = deque()
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        minutes = 0

        while queue and fresh:
            minutes += 1

            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

        return minutes if fresh == 0 else -1
        # end your solution

def main():
    m, n = map(int, input().split())
    grid = []
    for _ in range(m):
        row = list(map(int, input().split()))
        grid.append(row)

    sol = Solution()
    print(sol.minutesToRot(grid))

if __name__ == "__main__":
    main()

    
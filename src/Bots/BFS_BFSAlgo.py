from collections import deque

def bfs(board, root, color):
    x1, y1 = root
    q = deque()
    visited = []

    print(f"Queue : {q}")
    print(f"Visited : {visited}")

    q.append((x1, y1))
    visited.append((x1, y1))

    for x in range(0, len(board)):
        for y in range(0, len(board)):
            if board[x,y] == '':
                visited.append((x, y))

    while q:
        (x, y) = q.popleft()

        visited.append((x, y))
        if board[x, y] == 'k'+ color:
            return True
        else : 
            return False


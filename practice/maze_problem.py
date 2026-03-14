def helper(matrix, row, col, path, ans, visited):
    rows = len(matrix)
    cols = len(matrix[0])

    # Invalid move
    if row < 0 or col < 0 or row >= rows or col >= cols or matrix[row][col] == 0 or visited[row][col]:
        return

    # Destination reached
    if row == rows - 1 and col == cols - 1:
        ans.append(path)
        return

    visited[row][col] = True

    helper(matrix, row + 1, col, path + "D", ans, visited)
    helper(matrix, row, col + 1, path + "R", ans, visited)
    helper(matrix, row - 1, col, path + "U", ans, visited)
    helper(matrix, row, col - 1, path + "L", ans, visited)

    visited[row][col] = False


def find_path(matrix):
    ans = []
    visited = [[False for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
    
    if matrix[0][0] == 1:
        helper(matrix, 0, 0, "", ans, visited)
    
    return ans


matrix = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [1, 1, 0, 0],
    [0, 1, 1, 1]
]

print(find_path(matrix))

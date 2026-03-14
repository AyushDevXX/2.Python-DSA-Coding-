def helper(matrix, row, col, path, ans, visited):
    
    rows = len(matrix)
    cols = len(matrix[0])
    # base cases

    if row < 0 or col < 0 or row >= rows or col >= cols or matrix[row][col] == 0 or visited[row][col] == True:
        return
    
    if row == rows - 1 and col == cols -1:
        ans.append(path)

    visited[row][col] = True

    helper(matrix, row, col-1, path+"L", ans, visited)
    helper(matrix, row, col+1, path+"R", ans, visited)
    helper(matrix, row-1, col, path+"U", ans, visited)
    helper(matrix, row+1, col, path+"D", ans, visited)
    
    visited[row][col] = False


def maze_solver(matrix):
    path = ""
    ans = []

    visited = [[False for i in range(len(matrix[0]))] for j in range(len(matrix))]

    if matrix[0][0] == 1:
        helper(matrix, 0, 0, path, ans, visited)

    return ans
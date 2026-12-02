
# Program 41: Find All Words in Grid

def find_words(board, words):
    trie = {}

    for word in words:
        node = trie
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word

    rows = len(board)
    cols = len(board[0])
    found = set()

    def dfs(r, c, node):
        ch = board[r][c]

        if ch not in node:
            return

        node = node[ch]

        if "$" in node:
            found.add(node["$"])

        board[r][c] = "#"

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if board[nr][nc] != "#":
                    dfs(nr, nc, node)

        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie)

    return sorted(found)


rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

board = []

for i in range(rows):
    board.append(input(f"Enter row {i + 1}: ").split())

words = input("Enter words separated by spaces: ").split()

print("Words Found:", find_words(board, words))

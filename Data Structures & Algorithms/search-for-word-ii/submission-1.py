class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}
        for word in words:
            node = trie
            for char in word:
                if char not in node:
                    node[char] = {}
                node = node[char]
            node["#"] = word
        rows = len(board)
        cols = len(board[0])
        result = []
        def dfs(r, c, parent):
            char = board[r][c]
            if char not in parent:
                return

            node = parent[char]

            if "#" in node:
                result.append(node["#"])
                del node["#"]
            board[r][c] = "*"
            if r > 0 and board[r-1][c] != "*":
                dfs(r-1, c, node)
            if r < rows-1 and board[r+1][c] != "*":
                dfs(r+1, c, node)
            if c > 0 and board[r][c-1] != "*":
                dfs(r, c-1, node)
            if c < cols-1 and board[r][c+1] != "*":
                dfs(r, c+1, node)
            board[r][c] = char
            if not node:
                del parent[char]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie:
                    dfs(r, c, trie)
        return result
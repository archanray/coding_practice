class TrieNode:
    def __init__(self):
        self.children = {}
        self.idx = -1
        self.refs = 0
        
    def addWord(self, word, i):
        cur = self
        cur.refs += 1
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
            cur.refs += 1
        cur.idx = i

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for i in range(len(words)):
            root.addWord(words[i], i)
        
        m, n = len(board), len(board[0])
        res = []
        
        def dfs(r, c, node):
            if r < 0 or c < 0 or r >= m or c >= n or board[r][c] == "*" or board[r][c] not in node.children:
                return 0
            
            tmp = board[r][c]
            board[r][c] = "*"
            prev = node
            node = node.children[tmp]
            found = 0
            if node.idx != -1:
                res.append(words[node.idx])
                node.idx = -1
                found += 1
            
            found += dfs(r+1, c, node)
            found += dfs(r-1, c, node)
            found += dfs(r, c+1, node)
            found += dfs(r, c-1, node)
            
            board[r][c] = tmp
            node.refs -= found
            if not node.refs:
                del prev.children[tmp]
            return found
        
        for r in range(m):
            for c in range(n):
                root.refs -= dfs(r,c,root)
        return res

board = [
  ["a","b","c","d"],
  ["s","a","a","t"],
  ["a","c","k","e"],
  ["a","c","d","n"]
]
words = ["bat","cat","back","backend","stack"]

q = Solution()
print(q.findWords(board, words))

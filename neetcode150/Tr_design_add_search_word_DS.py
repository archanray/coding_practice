class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word:str) -> None:
        current_node = self.root
        for i in range(len(word)):
            if word[i] not in current_node.children:
                current_node.children[word[i]] = TrieNode()
            current_node = current_node.children[word[i]]
        current_node.end = True
        
    def search(self, word:str) -> bool:
        def dfs(idx, root):
            current_node = root
            for i in range(idx, len(word)):
                if word[i] == ".":
                    for child in current_node.children.values():
                        if dfs(i+1, child):
                            return True
                    return False
                else:
                    if word[i] not in current_node.children:
                        return False
                    current_node = current_node.children[word[i]]
            return current_node.end
        
        return dfs(0, self.root)
            
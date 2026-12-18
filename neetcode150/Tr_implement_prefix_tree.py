class TrieNode:
    def __init__(self):
        self.children = [None for _ in range(26)]
        self.EndOfWord = False 

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        start = ord("a")
        current_node = self.root
        for i in range(len(word)):
            c_index = ord(word[i]) - start
            if not current_node.children[c_index]:
                current_node.children[c_index] = TrieNode()
            current_node = current_node.children[c_index]
        current_node.EndOfWord = True

    def search(self, word: str) -> bool:
        start = ord("a")
        current_node = self.root
        for i in range(len(word)):
            c_index = ord(word[i]) - start
            if not current_node.children[c_index]:
                return False
            current_node = current_node.children[c_index]
        if current_node.EndOfWord == True:
            return True
        return False

    def startsWith(self, prefix: str) -> bool:
        start = ord("a")
        current_node = self.root
        for i in range(len(prefix)):
            c_index = ord(prefix[i]) - start
            if not current_node.children[c_index]:
                return False
            current_node = current_node.children[c_index]
        return True


        
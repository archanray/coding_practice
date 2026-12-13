from collections import defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        hashmap_t = defaultdict(int)
        for character in t:
            hashmap_t[character] = 1 + hashmap_t.get(character, 0)
        
        hashmap_window = defaultdict(int)
        l = 0
        result_length = float("inf")
        keys_count = len(hashmap_t)
        result = [-1,-1]
        counted_for = 0
        ns = len(s)
        for r in range(ns):
            present_char = s[r]
            hashmap_window[present_char] = 1 + hashmap_window.get(present_char, 0)
                
            if present_char in hashmap_t and hashmap_window[present_char] == hashmap_t[present_char]:
                counted_for += 1
            
            while counted_for == keys_count:
                if r - l + 1 < result_length:
                    result = [l,r]
                    result_length = r-l+1
                
                hashmap_window[s[l]] -= 1
                if s[l] in hashmap_t and hashmap_window[s[l]] < hashmap_t[s[l]]:
                    counted_for -= 1
                l += 1
                
        l, r = result
        return s[l:r+1] if result_length != float("inf") else ""

if __name__ == "__main__":
    q = Solution()
    s = "OUZODXYXAZV"
    t = "XXYZ"
    print(q.minWindow(s,t))
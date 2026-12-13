class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded_string = ""
        special_char = "#"
        for string in strs:
            encoded_string = f"{encoded_string}{len(string)}{special_char}{string}"
        return encoded_string

    def decode(self, s: str) -> list[str]:
        special_char = "#"
        output = []
        index = 0
        n = len(s)
        while index < n:
            next = index
            len_str = ""            
            while s[next] != special_char:
                len_str = f"{len_str}{s[next]}"
                next = next+1
            len_str = int(len_str)
            string = s[next+1:next+1+len_str]
            output.append(string)
            index = next+1+len_str
            pass
        return output
    
if __name__ == "__main__":
    q = Solution()
    Input = ["asdasdasd"]
    print(q.encode(Input))
    print(q.decode(q.encode(Input)))
    
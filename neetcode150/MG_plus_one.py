class Solution:
    def modOp(self, num):
        num = num+1
        if num > 9:
            return num%10, num // 10
        else:
            return num, 0
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)
        carry = 1

        for i in range(n-1, -1, -1):
            if carry == 0:
                continue
            val, carry = self.modOp(digits[i])
            digits[i] = val
            if i == 0 and carry == 1:
                digits.insert(0, carry)
        return digits

q = Solution()
digits=[9,9,9]
print(q.plusOne(digits))
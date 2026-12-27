class Solution:
    def sumOfSquares(self, n):
        output = 0
        while n:
            digit = n%10
            output += digit ** 2
            n = n// 10
        return output

    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumOfSquares(n)
        power  = lam = 1

        while slow != fast:
            if power == lam:
                slow=fast
                power *= 2
                lam = 0
            fast = self.sumOfSquares(fast)
            lam += 1
        return True if fast == 1 else False
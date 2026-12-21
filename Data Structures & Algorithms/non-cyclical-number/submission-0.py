class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            num = n
            
            res = 0
            while num:
                lastdigit = num % 10
                num = num // 10
                res += lastdigit ** 2

            if res == 1:
                return True
            elif res in seen:
                return False
            
            seen.add(res)
            n = res
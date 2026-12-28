class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        n, m = len(num1), len(num2)
        num1, num2 = num1[::-1], num2[::-1]
        res = [0] * (n+m)

        for i1 in range(n):
            for i2 in range(m):
                res[i1+i2] += int(num1[i1]) * int(num2[i2])
                res[i1+i2+1] += res[i1+i2] // 10
                res[i1+i2] =  res[i1+i2] % 10
        
        res = res[::-1]
        # remove leading zeros in res array
        i = 0
        while i < len(res) and res[i] == 0:
            i+=1
        
        return "".join(map(str, res[i:]))

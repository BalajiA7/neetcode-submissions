class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        n = len(num1)
        m = len(num2)
        res = [0] * (n + m)

        for i in range(m - 1, -1, -1):
            partial = self.helper(num1, num2[i])

            j = len(partial) - 1
            k = i + n

            while j >= 0:
                total = res[k] + partial[j]
                res[k] = total % 10
                res[k - 1] += total // 10

                j -= 1
                k -= 1

        # Remove leading zeros
        start = 0
        while start < len(res) - 1 and res[start] == 0:
            start += 1

        return "".join(map(str, res[start:]))

    def helper(self, num1: str, x: str) -> list:
        carry = 0
        res = []

        for i in range(len(num1) - 1, -1, -1):
            digit = int(num1[i]) * int(x) + carry
            res.append(digit % 10)
            carry = digit // 10

        if carry > 0:
            res.append(carry)

        res.reverse()
        return res
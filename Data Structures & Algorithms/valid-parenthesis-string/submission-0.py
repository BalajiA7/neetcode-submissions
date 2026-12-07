class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)
        memo = {}

        def dfs(idx, count):
            if count < 0:
                return False

            if idx == n:
                return count == 0
            
            if (idx, count) in memo:
                return memo[(idx, count)]

            c = s[idx]
            if c == '(':
                ans = dfs(idx+1, count+1)
            elif c == ')':
                ans = dfs(idx+1, count-1)
            else:
                ans = (dfs(idx+1, count+1) or 
                        dfs(idx+1, count-1) or 
                        dfs(idx+1, count))

            memo[(idx, count)] = ans
            return ans
            

        return dfs(0, 0)


        
        
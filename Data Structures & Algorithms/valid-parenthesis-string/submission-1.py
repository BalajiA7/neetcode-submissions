class Solution:
    def checkValidString(self, s: str) -> bool:
        minRange, maxRange = 0, 0

        for c in s:
            if c == '(':
               minRange+=1
               maxRange+=1
            elif c == ')':
                minRange-=1
                maxRange-=1
            else:
                minRange -=1
                maxRange +=1
            
            if minRange < 0:
                minRange = 0
            
            if maxRange < 0:
                return False
            
        return minRange == 0


        
        
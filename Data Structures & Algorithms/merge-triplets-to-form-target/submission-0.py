class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        x,y,z = target
        foundX = foundY = foundZ = False

        for a,b,c in triplets:
            if a > x or b > y or c > z:
                continue

            if a == x:
                foundX = True
            
            if b == y:
                foundY = True
            
            if c == z:
                foundZ = True
            
            if foundX and foundY and foundZ:
                return True

        return False
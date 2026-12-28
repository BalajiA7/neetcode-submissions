class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        x2,y2 = newInterval
        res = []
        flag = True

        for x1,y1 in intervals:
            if flag and x2 < x1:
                res.append([x2,y2])
                flag = False
            res.append([x1,y1])
        
        if flag:
            res.append(newInterval)
        
        i = 1
        while i < len(res):
            x1,y1 = res[i-1]
            x2,y2 = res[i]
            
            # overlaps
            if x2 <= y1:
                newSubInterval = [min(x1,x2), max(y1, y2)]
                #remove till i+1 and insert the new postion in the beggining
                # print("Before", res)
                res[i-1:i+1] = [newSubInterval]
                # print("after", res)
            else:
                i+=1

        return res

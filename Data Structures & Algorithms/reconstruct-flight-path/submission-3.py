class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        res = defaultdict(list)
        output = []
        
        # prepare a graph
        for src, dst in tickets:
            res[src].append(dst)
        
        for value in res.values():
            value.sort(reverse=True)
        
        print("RES", res)
        
        # Want to start at "JFK"
        stk = []
        stk.append("JFK")

        while stk:
            src = stk[-1]

            if not len(res[src]):
                output.append(src)
                stk.pop()
            else:
                dst = res[src].pop()
                stk.append(dst)
        
        return output[::-1]



        
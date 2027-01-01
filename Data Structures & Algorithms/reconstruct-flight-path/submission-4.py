class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adjList = defaultdict(list)
        output = []
        
        # Build the Graph
        for src, dst in tickets:
            adjList[src].append(dst)
        
        # Sort in reverse for O(1) pop
        for destinations in adjList.values():
            destinations.sort(reverse=True)
                
        stk = ["JFK"]
        while stk:
            src = stk[-1]

            if adjList[src]:
                # pop first destination and continue
                stk.append( adjList[src].pop())
            else:
                # if no desatination left add to output and pop
                output.append(stk.pop())
                
        return output[::-1]



        
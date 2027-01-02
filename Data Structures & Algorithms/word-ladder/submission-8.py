class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        # add the begin word to list
        wordList.append(beginWord)
        n = len(wordList)
        adjList = defaultdict(list)

        for i in range(n):
            s1 = wordList[i]
            for j in range(i + 1, n):
                s2 = wordList[j]
                # compare each charcter in s1 and s2 and
                # if they differ just by 1 character postion,add it to graph
                count = 0
                m = len(s1)
                for k in range(m):
                    if s1[k] != s2[k]:
                        count += 1
                if count == 1:
                    adjList[s1].append(s2)
                    adjList[s2].append(s1)

        # start traversing the adjList using BFS
        visited = set()
        queue = deque([beginWord])
        visited.add(beginWord)
        count = 1

        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()

                if word == endWord:
                    return count

                for edge in adjList[word]:
                    if edge not in visited:
                        visited.add(edge)
                        queue.append(edge)

            count += 1

        return 0

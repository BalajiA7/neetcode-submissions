class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        # add the begin word to list
        wordList.append(beginWord)
        n = len(wordList)
        adjList = defaultdict(list)

        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j+1:]
                adjList[pattern].append(word)
        
        print(adjList)

        # start traversing the adjList using BFS
        queue = deque([beginWord])
        visited = set([beginWord])
        count = 1

        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()

                if word == endWord:
                    return count

                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j+1:] 
                    for edge in adjList[pattern]:
                        if edge not in visited:
                            visited.add(edge)
                            queue.append(edge)

            count += 1

        return 0

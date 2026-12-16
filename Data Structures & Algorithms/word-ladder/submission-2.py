class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        def differByOneWord(a: str, b:str) -> bool:
            if len(a) != len(b):
                return False

            length = len(a)

            difCounter = 0
            for i in range(length):
                if a[i] != b[i]:
                    difCounter += 1

                if difCounter > 1:
                    return False

            return True

        # adjency map for each
        # bfs from beginWord to end
        adjencyMap = defaultdict(set)
        for originalWord in [beginWord] + wordList:
            for adjency in [beginWord] + wordList:
                if originalWord == adjency:
                    continue

                if differByOneWord(adjency, originalWord):
                    adjencyMap[originalWord].add(adjency)
                    adjencyMap[adjency].add(originalWord)


        queue = deque([beginWord])
        steps = 1
        visited = set()
        visited.add(beginWord)

        while queue:
            for i in range(len(queue)):
                currentWord = queue.popleft()
                if currentWord == endWord:
                    return steps

                adjencies = adjencyMap[currentWord]
                for adjency in adjencies:
                    if adjency not in visited:
                        visited.add(adjency)
                        queue.append(adjency)

            steps += 1

        return 0 # if not found
        

        
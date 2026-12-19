class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # topological sort
        adjenciesMap = defaultdict(list)
        indegree = [0] * numCourses

        for course, prerequisite in prerequisites:
            adjenciesMap[course].append(prerequisite)
            indegree[prerequisite] += 1

        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        processed = 0
        while queue:
            course = queue.popleft()
            processed += 1

            adjencies = adjenciesMap[course]
            for adjency in adjencies:
                indegree[adjency] -= 1
                if indegree[adjency] == 0:
                    queue.append(adjency)

        return processed == numCourses
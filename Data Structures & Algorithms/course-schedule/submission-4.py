class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # topological sort
        adjenciesMap = defaultdict(list)
        for course, prerequisite in prerequisites:
            adjenciesMap[course].append(prerequisite)

        visited = set()
        def dfsCourse(course: int) -> bool:
            if course in visited:
                return False
            adjencies = adjenciesMap[course]
            if len(adjencies) <= 0:
                return True

            visited.add(course)
            for adjency in adjencies:
                if not(dfsCourse(adjency)):
                    return False
            visited.remove(course)
            adjenciesMap[course] = []

            return True

        for course in range(numCourses):
            if not(dfsCourse(course)):
                return False

        return True
from collections import deque, defaultdict



class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        m = len(prerequisites)
        graph = defaultdict(list)
        counts = defaultdict(int)
        peaks = []

        for course, prereq in prerequisites:
            counts[course] += 1
            graph[prereq].append(course)

        for prereq in range(numCourses):
            if counts[prereq] == 0:
                peaks.append(prereq)
        res = []
        deq = deque(peaks)
        while deq:
            curr = deq.popleft()
            res.append(curr)
            for nxt in graph[curr]:
                counts[nxt] -= 1
                if counts[nxt] == 0:
                    deq.append(nxt)
        return len(res) == numCourses

obj = Solution()
numCourses = 5
prerequisites = [[1,4],[2,4],[3,1],[3,2]]
print(obj.canFinish(numCourses, prerequisites))

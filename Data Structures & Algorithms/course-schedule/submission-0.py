class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i:[] for i in range(numCourses)}
        for pre in prerequisites:
            graph[pre[0]].append(pre[1])
        
        visiting = set()  # track courses in current dfs path

        def dfs(course):
            if course in visiting:  # found cycle
                return False
            
            if graph[course] == []:  # reach the end of the dfs path
                return True
            
            visiting.add(course)       # add current course to path
            for pre in graph[course]:
                if not dfs(pre):
                    return False
            
            visiting.remove(course)
            graph[course] = []  # current course can be finish, avoid exploring again

            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True
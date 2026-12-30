class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        stack = [0]
        visited = {0}

        while stack:
            idx = stack.pop()
            for i in rooms[idx]:
                if i not in visited:
                    stack.append(i)
                    visited.add(i)
        
        for i in range(len(rooms)):
            if i not in visited:
                return False
        
        return True
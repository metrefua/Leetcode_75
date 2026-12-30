# **841. Keys and Rooms**

**Difficulty**: Medium
**Topic**: Staff / DFS / BFS / Graph Theory 

## **Explanation**

I use DFS (Depth-First Search) with a stack to explore all the rooms I can reach. I start from room 0 because it is the only room I can enter initially, and I add it to the visited set. While the stack is not empty, I take a room from it and check the keys inside. If I find a key for a room I haven't visited yet, I add that room to the stack and mark it as visited. This allows me to explore that room later. After exploring everything reachable from room 0, I check whether every room is in the visited set. If any room is missing, I return False; otherwise, I return True.

## **Complexity Analysis**

- **Time Complexity: O(n + k)**: I visit each room at most once and examine every key at most once. Here, n is the number of rooms and k is the total number of keys across all rooms.
- **Space Complexity: O(n)**: The visited set can store up to n rooms, and the stack can also hold up to n room numbers.

## **Edge Cases**

I handle a single room with no keys by returning True because room 0 is already visited. If a room contains a key to itself, I don't add it again because it is already in the visited set. If some rooms cannot be reached from room 0, they remain unvisited, so I return False.
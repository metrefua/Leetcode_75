# **547. Number of Provinces**

**Difficulty**: Medium\
**Topic**: Graph / DFS / Matrix

## **Explanation**

I use DFS (Depth-First Search) to find all the connected cities and count how many separate provinces exist. I start by creating a visited list to keep track of cities I've already explored. Then I go through every city. If a city hasn't been visited, I start DFS from it and increase res by one because I've found a new province. Inside DFS, I mark the current city as visited and check its connections with every other city. If another city is connected and hasn't been visited, I recursively explore it. This continues until I've visited every city belonging to that province. After checking all cities, res gives me the total number of provinces.

## **Complexity Analysis**

- **Time Complexity: O(n²)**: There are n cities, and for each city visited by DFS, I check its entire row in the adjacency matrix, which contains n entries. Therefore, the total work is O(n²).
- **Space Complexity: O(n)**: I use O(n) space for the visited list. The recursive DFS call stack can also grow up to O(n) in the worst case.

## **Edge Cases**

I handle a single city by returning 1 because that city forms its own province. If every city is connected to every other city, DFS visits them all in one traversal, so I return 1. If no cities are connected, each city starts a new DFS traversal, so the number of provinces equals the number of cities.
# **739. Daily Temperatures**

**Difficulty**: Medium
**Topic**: Staff / Array / Stack / Monotonic Stack

## **Explanation**

I use a monotonic decreasing stack to keep track of the days whose warmer temperatures I haven't found yet. I store the indices instead of the actual temperatures because I need the positions to calculate how many days to wait. I start by creating an answer list filled with zeros. Then I go through each temperature. If the current temperature is warmer than the temperature at the index on top of the stack, I know I've found a warmer day for that previous day. I calculate the difference between the current index and the previous index, store it in ans, and remove that index from the stack. I repeat this while the current temperature is warmer than the temperatures at the top of the stack. Finally, I push the current index onto the stack. Any indices left in the stack have no warmer day ahead, so their answers remain 0.

## **Complexity Analysis**

- **Time Complexity: O(n)**: Although there is a while loop inside the for loop, each index is pushed onto the stack once and popped at most once. Therefore, the total number of stack operations is O(n).
- **Space Complexity: O(n)**: The stack can store up to n indices, and the answer list contains n elements.

## **Edge Cases**

I handle an empty temperature list by returning an empty list. If all temperatures are decreasing or equal, no warmer day is found, so all answers remain 0. If all temperatures are increasing, each day gets an answer of 1 except the last day, which remains 0. I also use a strict less-than comparison, so an equal temperature does not count as a warmer day.
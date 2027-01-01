# **2336. Smallest Number in Infinite Set**

**Difficulty**: Medium
**Topic**: Heap / Hash Table / Design

## **Explanation**

I use a variable called smallest to keep track of the smallest available number, starting from 1. I also use a set called removed to store numbers that have already been removed from the infinite set. When popSmallest is called, I save the current smallest number, add it to removed, and increase smallest by one. Then I use a while loop to skip any numbers that are already in removed so that smallest always points to an available number. When addBack is called, I first check if the number was previously removed. If it was, I remove it from the removed set. If that number is smaller than my current smallest, I update smallest so it can be returned next time.

## **Complexity Analysis**

- **Time Complexity: O(1) average** for addBack because set lookup and removal take O(1) average time. For popSmallest, the while loop may skip several removed numbers, but each number is skipped at most once between updates, so the overall cost is amortized O(1) per call.
- **Space Complexity: O(n)**: The removed set stores numbers that have been popped and have not been added back. In the worst case, it can contain n removed numbers.

## **Edge Cases**

I handle the initial state by returning 1 on the first popSmallest call. If I add back a number that was never removed, nothing changes because it is not in the removed set. If I add back a previously removed number smaller than smallest, I update smallest so that number can be returned first. If I add back a number larger than smallest, it becomes available again without changing the current smallest number.
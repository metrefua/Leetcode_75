# **2462. Total Cost to Hire K Workers**

**Difficulty**: Medium
**Topic**: Array / Heap / Priority Queue / Greedy

## **Explanation**

I use a min-heap to efficiently select the worker with the lowest cost from the available candidates at the front and back of the array. I store each worker as a pair containing their cost and index because the index helps me decide which side to refill after hiring someone. First, I add the first candidates workers to the heap. Then I calculate the starting position of the back group and add those workers too. Inside the while loop, I remove the smallest pair from the heap and add its cost to total_cost. If there are still workers between the front and back groups, I refill the side from which the selected worker came. If the selected index is from the front, I move front forward and add the next worker from that side. Otherwise, I move back backward and add the next worker from the back. I repeat this until I hire k workers, then return the total cost.

## **Complexity Analysis**

- **Time Complexity: O(n + k log c)**: Initializing the heap takes O(c log c), where c is the number of workers initially added. Each of the k hiring rounds performs a heap removal and may perform one insertion, both taking O(log c). Therefore, the overall complexity is O(n + k log c) when including the initial heap construction.
- **Space Complexity: O(c)**: The heap stores at most 2 × candidates workers, so the extra space is O(candidates).

## **Edge Cases**

I handle candidates larger than half the array by avoiding overlapping front and back groups through the back starting position. If k equals the number of workers, I continue hiring until everyone is selected. If two workers have the same cost, their indices help the heap select the worker with the smaller index first, following the problem's tie-breaking rule.
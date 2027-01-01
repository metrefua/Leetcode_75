# **2542. Maximum Subsequence Score**

**Difficulty**: Medium
**Topic**: Array / Sorting / Heap / Greedy

## **Explanation**

I use sorting and a min-heap to find the maximum possible score. First, I combine the values from nums1 and nums2 into pairs so that each pair keeps its original relationship. Then I sort the pairs in descending order based on num2 because I want to consider the largest possible minimum value from nums2 first. I go through the sorted pairs and push each num1 value into a min-heap while adding it to current_sum. Whenever the heap contains exactly k elements, I calculate the score by multiplying current_sum by the current num2. Since the pairs are sorted in descending order, the current num2 is the smallest num2 among the selected pairs. I update max_score if I find a better result, then remove the smallest num1 from the heap to make room for future values. After checking all possible groups, I return max_score.

## **Complexity Analysis**

- **Time Complexity: O(n log n)**: Creating the pairs takes O(n). Sorting takes O(n log n), and processing the pairs takes O(n log k) because heap insertion and removal take O(log k). Overall, sorting dominates the time complexity.
- **Space Complexity: O(n)**: The pairs list stores n pairs, and the min-heap stores at most k elements. Therefore, the total extra space is O(n).

## **Edge Cases**

I handle k = 1 by selecting one pair at a time and calculating its score. If k equals the length of the arrays, all pairs must be selected, and the algorithm calculates the score using the smallest num2 among them. If there are duplicate values in nums1 or nums2, the heap and sorting process still handle them correctly.
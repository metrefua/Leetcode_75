# **215. Kth Largest Element in an Array**

**Difficulty**: Medium
**Topic**: Array / Heap / Priority Queue

## **Explanation**

I use a min-heap to keep track of the k largest numbers in the array. I go through each number and push it into the heap. If the heap size becomes greater than k, I remove the smallest element using heappop. This ensures that the heap always keeps only the k largest numbers seen so far. After processing all the numbers, the heap contains the k largest elements, and the smallest among them is at the root of the min-heap. Therefore, heap[0] gives me the kth largest element.

## **Complexity Analysis**

- **Time Complexity: O(n log k)**: I process all n numbers. Each insertion takes O(log k), and removing the smallest element also takes O(log k) when the heap size exceeds k.
- **Space Complexity: O(k)**: The heap stores at most k elements.

## **Edge Cases**

I handle k = 1 by keeping only the largest number in the heap. If k equals the length of the array, the heap keeps every element, and the smallest element becomes the kth largest. Duplicate values are also handled correctly because the heap stores repeated numbers separately.
# 1679. Max Number of K-Sum Pairs

**Difficulty**: Medium
**Topic**: Two Pointers


## Explanation
    I use a dictionary called seen to keep track of numbers I have already encountered and how many times they appear without being paired. For each number, I calculate its complement by subtracting it from k. If that complement is already in the dictionary, it means I can form a pair whose sum equals k, so I increase the operation count and decrease the complement's frequency. If its frequency becomes zero, I remove it from the dictionary. If the complement is not found, I store the current number or increase its frequency if it already exists. After checking all the numbers, I return the total number of pairs I formed.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the array once, and dictionary lookups, insertions, updates, and removals take O(1) average time.
    - **Space Complexity: O(n)**: In the worst case, It may store almost all the elements in the dictionary if it cannot find matching pairs.
## Edge Cases
    Duplicates, such as [3, 3, 3, 3] with k = 6, are handled using the frequency dictionary so I can form two pairs instead of counting the same number incorrectly. Negative numbers need no special handling because I calculate their complements in the same way. If no two numbers add up to k, such as [1, 2, 3] with k = 10, the function returns 0.
   
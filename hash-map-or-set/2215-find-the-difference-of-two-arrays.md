# 2215. Find the Difference of Two Arrays

**Difficulty**: Easy
**Topic**: Hash Set / Array


## Explanation
    I use a dictionary to keep track of the numbers that appear in only one of the two arrays. First, I go through nums1 and check whether each number exists in nums2 and whether I have already added it to the first list. If it doesn't exist in nums2 and hasn't been added before, I store it. I do the same thing for nums2, checking against nums1. Finally, I put both lists into answer and return them. This also prevents duplicate numbers from appearing in the result.
    
## Complexity Analysis
    - **Time Complexity: O(n²+m²+nm)**: Checking whether a number exists in the other array takes O(m) or O(n), and checking whether it is already in the result list can also take linear time. Repeating these checks for every element gives the quadratic terms.
    - **Space Complexity: O(n+m)**: In the worst case, the dictionary lists can store all distinct elements from both arrays.
## Edge Cases
    If both arrays contain exactly the same numbers, both result lists will be empty. If one array contains numbers that never appear in the other, those numbers will be added to its corresponding result list. If an array contains duplicates, I only add each number once because I check whether it is already in the result list.

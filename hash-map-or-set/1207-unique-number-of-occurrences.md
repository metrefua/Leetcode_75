# 1207. Unique Number of Occurrences

**Difficulty**: Easy
**Topic**: Hash Map


## Explanation
    I use Counter to count how many times each number appears in the array. Then I go through those frequencies and check whether I have already seen the same frequency in my unique list. If a frequency appears more than once, it means two different numbers have the same number of occurrences, so I return False. If I finish checking all the frequencies without finding a duplicate, I return True.

## Complexity Analysis
    - **Time Complexity: O(n²)**: Counting the numbers takes O(n), but checking frequency in unique takes O(n) in the worst case. Since this check happens for each distinct number, the total can reach O(n²).
    - **Space Complexity: O(n)**: The Counter and unique list can both store up to n elements in the worst case.
## Edge Cases
    If the array contains only one number, its occurrence count is automatically unique, so I return True. If two different numbers appear the same number of times, such as [1, 2, 1, 2], I return False. An empty array also returns True because there are no repeated frequencies.
   
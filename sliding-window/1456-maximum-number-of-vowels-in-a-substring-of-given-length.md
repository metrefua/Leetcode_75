# 1456. Maximum Number of Vowels in a Substring of Given Length

**Difficulty**: Medium
**Topic**: Sliding Window


## Explanation
    I use a sliding window to find the maximum number of vowels in any substring of length k. First, I count the vowels in the first window. Then, as I move the window forward, I check the character leaving the window and decrease the count if it is a vowel. I also check the new character entering the window and increase the count if it is a vowel. After each move, I update max_vowel if I find a higher count. This way, I don't have to count all the vowels again for every substring.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I count the first k characters once, then move through the remaining characters once. Each update takes constant time.
    - **Space Complexity: O(1)**: I only use a fixed set of vowels and a few variables, regardless of the input size.
## Edge Cases
    If the string contains no vowels, the answer is 0. If all characters in a window are vowels, the answer is k. The code also handles vowels at the beginning or end of the string because I check both the character leaving the window and the character entering it.

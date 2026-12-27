# 1657. Determine if Two Strings Are Close

**Difficulty**: Medium
**Topic**: Hash Map


## Explanation
    I check two things to decide whether the strings are close. First, I compare their character sets to make sure both strings contain exactly the same characters. This is important because I can change the order of characters or swap their frequencies, but I cannot introduce a completely new character. Second, I use Counter to count how many times each character appears, then sort those frequencies and compare them. If both conditions are true, the strings are close; otherwise, they are not.
    
## Complexity Analysis
    - **Time Complexity: O(nlogn)**: Creating the counters and character sets takes O(n). Sorting the frequency values takes O(nlogn) in the worst case, where n is the string length.
    - **Space Complexity: O(n)**: The counters, character sets, and sorted frequency lists can require space proportional to the number of distinct characters.
## Edge Cases
    If both strings are identical, they automatically satisfy both conditions. If they contain different characters, I return False because I cannot create a character that doesn't already exist. Strings with the same characters but different frequencies can still be close if their frequency counts match after sorting. For example, "abbccc" and "aabbbcc" have the same character set and the same sorted frequencies, so I return True.

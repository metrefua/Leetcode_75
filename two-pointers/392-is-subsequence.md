# 392. Is Subsequence

**Difficulty**: Easy
**Topic**: Two Pointers


## Explanation
    I use a pointer i to keep track of how many characters of s I have matched so far. I go through each character in t and check if it matches the current character in s. If they match, I move i forward to look for the next character. If they don't match, I simply continue searching through t without moving the pointer. After checking all characters in t, I compare i with the length of s. If they are equal, it means I found all the characters of s in the correct order, so I return True; otherwise, I return False.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through string t once, checking each character at most once, where n is the length of t.
    - **Space Complexity: O(1)**: I only use one pointer variable, i, without creating any additional data structures.
## Edge Cases
    An empty s is always a subsequence because all its characters are already matched. If s contains characters that don't appear in t, such as s = "ax" and t = "abc", the function returns False. Repeated characters, such as s = "aab" and t = "aaabb", are handled correctly because I move the pointer forward only when the current character matches.
   
# 2390. Removing Stars From a String

**Difficulty**: Medium
**Topic**: Stack


## Explanation
    I use a stack to keep track of the characters that haven't been removed. As I go through the string, I check each character. If it's a normal character, I add it to the stack. If it's a *, I remove the last character from the stack because the star deletes the character immediately before it. After processing the whole string, I join the remaining characters to get the final result.

## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the string once, and each character is pushed onto or popped from the stack at most once. Joining the remaining characters also takes O(n). 
    - **Space Complexity: O(n)**: In the worst case, the stack stores all the characters if there are no stars.
## Edge Cases
    If the string contains no stars, I return the original string because nothing needs to be removed. If every character is removed, such as "leet**", I return an empty string. If there are multiple stars, each one removes the most recently added character, so the stack handles them in the correct order.

# 394. Decode String

**Difficulty**: Medium
**Topic**: Stack


## Explanation
    I use a stack to remember what I was building before entering a set of brackets. As I go through the string, I collect digits to get the repetition number, even when the number has multiple digits. When I reach [, I save the current string and repetition number on the stack, then start building a new string inside the brackets. When I reach ], I take the saved values back and repeat the current string the required number of times, adding it to the previous string. I keep doing this until I reach the end, then return the decoded string.
## Complexity Analysis
    - **Time Complexity: O(n+m)**: Here, n is the length of the encoded string and m is the length of the final decoded string. I process each input character once, but building the decoded result takes additional time depending on how large the final string becomes. 
    - **Space Complexity: O(n+m)**: The stack can store information from the nested brackets, and curr_str needs space for the decoded result. The final decoded string can be much larger than the original input.
## Edge Cases
    If the string contains no brackets, I simply return it as it is. If a repetition number has multiple digits, such as "12[a]", I correctly build the number digit by digit. Nested patterns such as "3[a2[c]]" also work because I save the previous string and repetition number each time I enter a new pair of brackets.
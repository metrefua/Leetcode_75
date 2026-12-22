# 443. String Compression

**Difficulty**: Medium
**Topic**: Array/String


## Explanation
    I use two pointers, read and write, to compress the characters in place. The read pointer goes through the array to identify consecutive groups of the same character, while write keeps track of where the compressed result should be stored. I use count to track how many times each character appears consecutively. When I reach a different character or the end of the array, I write the character at the current write position. If its count is greater than 1, I convert the count into a string and write each digit separately. I then reset the count and continue until all characters are processed. Finally, I return write, which represents the length of the compressed array.

## Complexity Analysis
    - **Time Complexity: O(n)**: I traverse the array once using the read pointer. Writing the characters and count digits also takes linear time overall.
    - **Space Complexity: O(1)**: I modify the original array directly and only use a few variables. Converting a count to a string requires at most O(log n) temporary space, which is conventionally treated as O(1) for this problem's bounded input size.
## Edge Cases
    A single character, such as ["a"], needs no compression, so I simply write the character. Consecutive duplicates, such as ["a","a","b"], are compressed by writing the character followed by its count. Counts greater than 9, such as ten consecutive "a" characters, are handled by writing each digit separately. Characters that do not repeat are written without adding a count.
   
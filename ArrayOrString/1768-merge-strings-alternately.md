# 1768. Merge Strings Alternately

**Difficulty**: Easy
**Topic**: Array/String


## Explanation
- First I declared variable result with empty list(I used string first but string is immutable which increases the complexity by copying each time when it is appended) which I am going to use it to append alternately. I declared variables to get the length of both words which we will use later. I iterated through the length of the shortest word so that I append one letter from word1 then one letter from word2 to the result. I used if statement if a string is longer than the other to append the additional letters on our result. Finally, I return the merged String "result" by using join method to change the list to string.


## Complexity Analysis
- **Time Complexity: O(n+m)**
    The first iteration's complexity is O(min(n,m)) because with 2 O(1) amortized works in it. 
    The remaining slices are O(|n-m|)
    .join() is O(n+m)
        when we simplify O2(min(n,m)) + O(|n-m|) + O(n+m)
        because O(min(n,m)) + O(|n-m|) cann't be greater than O(n+m) + O(n+m) = O2(n+m) ignoring constant 2 we get complexity of **O(n+m)**.

- **Space Complexity: O(n+m)**
    result list stores from both words which gives us **O(n+m)** complexity.

## Edge Cases

- Both words have equal lengths
    Merged alternately until both words end.
- First word is longer
    Remaining characters of word1 are appended.
- Second word is longer
    Remaining characters of word2 are appended.
- First word is empty
    The entire second word is returned.
- Second word is empty
    The entire first word is returned.
- Both words are empty
    An empty string is returned.

    


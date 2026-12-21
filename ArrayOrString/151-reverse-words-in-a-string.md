# 151. Reverse Words in a String

**Difficulty**: Medium
**Topic**: Array/String


## Explanation
    Here I used join and split methods. First "s" splited to list automatically removing extra spaces then reversed by using slicing method then joined back to string with single space between. Returns the resulting string

## Complexity Analysis
    - **Time Complexity: O(n)** - All joining, spliting and reversing takes linear time complexity
    - **Space Complexity: O(n)** - Creates list of words and a new reversed string 
## Edge Cases
    For multiple spaces between words and leading and trailing spaces - I used split method
    


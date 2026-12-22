# 345. Reverse Vowels of a String

**Difficulty**: Easy
**Topic**: Array/String


## Explanation
    I first convert the string into a list so I can modify its characters. I create a set containing uppercase and lowercase vowels, then use two pointers, one starting from the beginning and the other from the end. I move each pointer past consonants until both point to vowels. When that happens, I swap the vowels and move both pointers inward. Finally, I join the list back into a string and return it. 

## Complexity Analysis
    - **Time Complexity: O(n)**: We traverse the string using two pointers. Each pointer moves toward the other, so the string is scanned at most once.
    - **Space Complexity: O(n)**: Converting the string into a list requires additional space proportional to the string length. The vowel set uses constant space.
## Edge Cases
    No vowels, such as "rhythm", require no swaps, so the string remains unchanged. A string with only vowels, such as "aeiou", works because I swap vowels from both ends. Uppercase vowels need no special handling because I included both uppercase and lowercase vowels in the set.
   
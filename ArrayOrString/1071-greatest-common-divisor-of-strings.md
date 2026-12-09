# 1071 Greatest Common Divisor of Strings

**Difficulty**: Easy
**Topic**: Array/String


## Explanation
- Here I used Euclidean Algorithm of math. First I checked if str1 + str2 are equal to str2 + str1 to check if they are same, Which tell as there exist common repeating string. If it they are not equal then it returns "". I Used Euclidean algorithm to calculate the greatest common divisor of two numbers. Then I returned the first gcd characters of str1 which gives the longest string that divides both strings.


## Complexity Analysis
- **Time Complexity: O(n+m)**

- **Space Complexity: O(n+m)**

## Edge Cases

- Both strings are identical
    The GCD equals the length of the strings, return the entire string.
- One string is empty
    The GCD of the lengths is zero producing an empty slice
- Strings have incompatible patterns
    The concatenation comparison fails, return "".
- Both strings are empty
    The GCD is zero, resulting empty string.

    


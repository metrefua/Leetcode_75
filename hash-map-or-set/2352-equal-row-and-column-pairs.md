# 2352. Equal Row and Column Pairs

**Difficulty**: Medium
**Topic**: Array / Matrix


## Explanation
    I solve this by first collecting all the columns and storing them as lists. I use two nested loops to go through the grid and build each column one element at a time. Once I have all the columns, I compare each one with every row in the original grid. Whenever a column matches a row exactly, I increase pairs by one. I count every match because the same row or column can be part of more than one matching pair.
    
## Complexity Analysis
    - **Time Complexity: O(n³)**: Building all the columns takes O(n²). Then I compare each of the n columns with all n rows. Each comparison can take O(n), giving O(n³) overall. 
    - **Space Complexity: O(n²)**: I store all n columns, and each column contains n elements.
## Edge Cases
    If the grid contains identical rows and columns, I count every matching pair, including multiple matches involving the same row or column. If no row matches any column, I return 0. A single-element grid such as [[5]] returns 1 because its only row and column are equal.

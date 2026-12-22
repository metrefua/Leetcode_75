# 605. Can Place Flowers

**Difficulty**: Easy
**Topic**: Array/String


## Explanation
    First, we need to check if n is 0, which tell us we don't need to plant flowers. Iterate through each position in the flowerbed and checked if current position is empty. If current position is empty check whether the left and right positions are also empty or if the current position is at the end. If both sides are available, plant a flower by changing 0 to 1 and decrease n by one. If all required flowers are planted return True. If we finish checking the flowerbed and still have flowers left to plant(n>0), return False

## Complexity Analysis
    - **Time Complexity: O(n)**: Because of the iteration.
    - **Space Complexity: O(1)**: We only use a few variables and modify the original flowerbed
## Edge Cases
    - When no flowers needed n==0, the function immediately returns True without checking the flowerbed.
    - First or last position: The code handles the edges separately to avoid accessing an index outside the list.
    - Flowers next to each other: Both neighboring positions are checked before planting, so flowers are never placed side by side.
    - Not enough space: If there aren't enough empty positions to plant all the flowers, the function returns False.
    

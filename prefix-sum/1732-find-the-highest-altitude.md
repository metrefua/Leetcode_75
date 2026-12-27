# 1732. Find the Highest Altitude

**Difficulty**: Easy
**Topic**: Prefix Sum


## Explanation
    I start with an altitude of 0 because that's where the biker begins. Then I go through the gain array and keep adding each value to the previous altitude. I store every new altitude in the sums list so I can compare them later. At the end, I return the highest altitude from the list.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the gain array once, and finding the maximum altitude takes another pass through the sums list. Both operations are O(n).
    - **Space Complexity: O(n)**: I store every altitude in the sums list, including the starting altitude of 0. 
## Edge Cases
    If the gain array is empty, I return 0 because the starting altitude is the only altitude. If all gains are negative, the highest altitude remains 0. If the gains are all positive, the final altitude will be the highest one.

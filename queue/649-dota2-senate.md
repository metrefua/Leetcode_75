# 649. Dota2 Senate

**Difficulty**: Medium
**Topic**: Queue


## Explanation
    I use two queues to keep track of the positions of the Radiant and Dire senators. First, I go through the senate string and store the index of each senator in the correct queue. Then, while both parties still have senators, I take the first available senator from each queue and compare their positions. The senator with the smaller index gets to act first and bans the other senator. Since the winning senator gets another turn in the next round, I add the length of the original string to their index and put them back into their queue. I keep repeating this until one party has no senators left. The party that still has senators wins.
    
## Complexity Analysis
    - **Time Complexity: O(n²) **: Each senator can be removed from the front of a list using pop(0), which takes O(n) because the remaining elements shift. Since this can happen for multiple senators across several rounds, the worst-case time complexity is O(n²).
    - **Space Complexity: O(n)**: I store the indices of all senators in the two queues, so the total space grows with the length of the senate string.
## Edge Cases
    If all senators belong to Radiant, the Dire queue stays empty, so Radiant wins immediately. The same happens if all senators belong to Dire. If both parties are present, I compare their original positions to decide who gets to ban first. Adding len(senate) to the winning senator's index allows me to represent their next turn in the following round.
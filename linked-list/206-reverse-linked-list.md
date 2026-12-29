# 206. Reverse Linked List


**Difficulty**: Easy
**Topic**: Linked List


## Explanation
    I use three pointers to reverse the linked list without creating a new one. I start with prev set to None and current pointing to the head. For each node, I first save the next node in nextNode because I don't want to lose the rest of the list when I change the link. Then I make the current node point backward to prev. After that, I move prev and current one step forward. I repeat this until I reach the end of the list. Finally, prev points to the new head of the reversed list, so I return it.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I visit every node exactly once, and each operation inside the loop takes constant time.
    - **Space Complexity: O(1)**: I only use three pointers, regardless of the number of nodes. I reverse the existing links instead of creating a new list.
## Edge Cases
    If the list is empty, current is already None, so I return None. If the list contains only one node, there is nothing to reverse, so I return that same node. If the list has multiple nodes, I reverse all the links and make the original last node the new head.
# 328. Odd Even Linked List
Difficulty: Medium

**Difficulty**: Medium
**Topic**: Linked List


## Explanation
    I use two pointers to separate the nodes based on their positions, not their values. The odd pointer keeps track of the nodes at odd positions, while the even pointer handles the nodes at even positions. I also save evenHead because I will need it later to connect the two groups. Inside the loop, I first connect the current odd node to the next odd node and move the odd pointer forward. Then I connect the current even node to the next even node and move the even pointer forward. Once all nodes are separated, I connect the last odd node to evenHead. This gives me a list with all odd-positioned nodes first, followed by all even-positioned nodes.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the linked list once, and each pointer moves forward through the nodes.
    - **Space Complexity: O(1)**: I rearrange the existing links without creating another list or additional nodes. I only use a few pointers.
## Edge Cases
    If the list is empty or contains only one node, I return it as it is because there is nothing to rearrange. If the list has two nodes, their order stays the same because the first is already odd-positioned and the second is even-positioned. If the list has an odd number of nodes, the extra node belongs to the odd-positioned group and stays before the even-positioned nodes.
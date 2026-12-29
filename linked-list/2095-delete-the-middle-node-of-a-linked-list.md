# 2095. Delete the Middle Node of a Linked List
Difficulty: Medium

**Difficulty**: Medium
**Topic**: Linked List


## Explanation
    I use two pointers, slow and fast, to find the middle node without having to count all the nodes first. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. I also keep a prev pointer to remember the node just before slow. When the loop finishes, slow is pointing to the middle node, so I skip it by connecting prev.next to slow.next. If the list has only one node, I return None because deleting its middle node leaves an empty list.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: The fast pointer moves two steps at a time, so I only need to traverse the list once to find the middle node.
    - **Space Complexity: O(1)**: I only use three pointers, regardless of how many nodes are in the list.
## Edge Cases
    If the linked list contains only one node, I return None because deleting that node leaves an empty list. If it contains two nodes, the second node is the middle, so I remove it and keep the first node. If the list has an odd number of nodes, the middle node is removed correctly.
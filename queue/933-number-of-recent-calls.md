# 933. Number of Recent Calls

**Difficulty**: Easy
**Topic**: Queue


## Explanation
    I use a queue to keep track of the times when requests arrive. Whenever ping() is called, I add the new time t to the queue. Then I remove any older requests that fall outside the last 3000 milliseconds. I keep removing them from the front until every remaining request is within the allowed time range. Finally, I return the number of requests still in the queue.
    
## Complexity Analysis
    - **Time Complexity: O(n) per ping in the worst case**: Adding a new request takes O(1), but pop(0) takes O(n) because the remaining elements need to shift. The while loop may also remove multiple requests in one call.
    - **Space Complexity: O(n)**: In the worst case, the queue stores all requests that fall within the 3000-millisecond window.
## Edge Cases
    If there are no previous requests, the first ping is added and the method returns 1. If a request is exactly 3000 milliseconds older than the current ping, I keep it because the condition removes only requests where the difference is greater than 3000. If several old requests fall outside the time range, I remove all of them before returning the count.
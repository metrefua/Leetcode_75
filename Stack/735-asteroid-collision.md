# 735. Asteroid Collision

**Difficulty**: Medium
**Topic**: Stack


## Explanation
    I use a stack to keep track of the asteroids that are still moving. As I go through the array, I check whether the current asteroid can collide with the last asteroid in the stack. A collision only happens when the previous asteroid is moving right (positive) and the current one is moving left (negative). When they collide, the smaller asteroid gets destroyed. If both have the same size, they both disappear. I use the stack because it allows me to compare the current asteroid with the most recent asteroid that is still alive.
## Complexity Analysis
    - **Time Complexity: O(n)**: Each asteroid is added to the stack once and can be removed at most once. Even though there is a while loop, the total number of removals across the entire algorithm cannot exceed n. 
    - **Space Complexity: O(n)**: In the worst case, no asteroids collide, so the stack stores all n asteroids.
## Edge Cases
    If all asteroids move in the same direction, none of them collide, so I return them all. If two asteroids moving toward each other have the same size, both disappear. If a larger asteroid moving left meets a smaller asteroid moving right, the smaller one is destroyed, and the larger one may continue colliding with other asteroids moving right.
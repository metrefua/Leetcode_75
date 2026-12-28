class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for asteroid in asteroids:
            if stack and stack[-1] > 0:
                if asteroid > 0:
                    stack.append(asteroid)
                else:
                    if abs(asteroid) > stack[-1]:
                        stack.pop()
                        while len(stack) >= 1 and stack[-1] > 0:
                            if abs(asteroid) > stack[-1]:
                                stack.pop()
                        stack.append(asteroid)

                    elif abs(asteroid) == stack[-1]:
                        stack.pop()
            else:
                if len(stack) == 0:
                    stack.append(asteroid)
                else:
                    if stack[-2] >= abs(stack[-1]):
                        stack.pop()

        return stack
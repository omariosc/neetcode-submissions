class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            if not stack or stack[-1] < 0 or (stack[-1] > 0 and a > 0):
                stack.append(a)
            elif stack and stack[-1] > 0 and stack[-1] == -a:
                stack.pop()
            elif stack and stack[-1] > 0 and stack[-1] < -a:
                stack[-1] -= a
        return stack
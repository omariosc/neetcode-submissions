class Solution:
    def isHappy(self, n: int) -> bool:
        slow = nextHappy(str(n))
        fast = nextHappy(str(nextHappy(str(n))))
        while slow != fast and slow != 1:
            slow = nextHappy(str(slow))
            fast = nextHappy(str(nextHappy(str(fast))))
        if slow == fast: return False
        return True

        
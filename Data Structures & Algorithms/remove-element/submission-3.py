class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        R = len(nums) - 1
        L = 0
        for L in range(0, len(nums)):
            while R >= 0 and nums[R] == val:
                R -= 1
            if nums[L] == val:
                nums[L], nums[R] = nums[R], nums[L]
            if L == R:
                break
        return L + 1 if L > 0 else 0

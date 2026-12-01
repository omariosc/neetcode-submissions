class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1: return len(nums)

        hs = set(nums)
        hm = {}
        longest = 1
        for i in range(len(nums)):
            j, candidate = i-1, 0
            while j not in hm and j in hs:
                j -= 1
                candidate += 1
            hm[j] = candidate
            longest = max(longest, candidate)
        return longest
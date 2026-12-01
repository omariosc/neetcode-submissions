class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        hm = {}
        longest = 0
        for i in range(len(nums)):
            j, candidate = i-1, 1
            while j not in hm and (j-1) in hs:
                j -= 1
                candidate += 1
            hm[j] = candidate
            longest = max(longest, candidate)
        return longest
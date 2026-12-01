class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefixSum = [0]
        for n in nums:
            prefixSum.append(prefixSum[-1] + n)
        for i in range(2, len(nums)):
            for j in range(i - 1):
                if (prefixSum[i] - prefixSum[j]) % k == 0:
                    return True
        return False
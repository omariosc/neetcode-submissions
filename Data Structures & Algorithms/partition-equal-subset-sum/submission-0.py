class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False

        ROWS, COLS = len(nums) + 1, total + 1
        target = total // 2
        dp = [[0] * COLS for _ in range(ROWS)]

        for i in range(ROWS):
            for j in range(COLS):
                if i == 0 or j == 0:
                    continue
                dp[i][j] = max(dp[i-1][j], i + dp[i-1][j-1])
                if dp[i][j] == target:
                    return True

        return False
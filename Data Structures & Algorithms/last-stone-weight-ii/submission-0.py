class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        stones.sort(reverse=True)
        res = stones[0]
        for stone in stones[1:]:
            if res == 0:
                res = stone
            elif res == stone:
                res = 0
            elif res > stone:
                res -= stone
            elif res < stone:
                res = stone - res
        return res
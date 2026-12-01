class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:        
        memo = {}
        def dfs(i: int, zeroes: int, ones: int, curr: int):
            if (i, zeroes, ones) in memo:
                return memo[(i, zeroes, ones)]
            if zeroes < 0 or ones < 0:
                return 0
            if i == len(strs):
                return curr

            skip = dfs(i + 1, zeroes, ones, curr)
            take = dfs(i + 1, zeroes - strs[i].count("0"), ones - strs[i].count("1"), curr + 1)
            memo[(i, zeroes, ones)] = max(skip, take)
            return memo[(i, zeroes, ones)]
        
        return dfs(0, m, n, 0)

            

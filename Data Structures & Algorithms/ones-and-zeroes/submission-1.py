class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:        
        memo = {}
        counts = {s: (s.count("0"), s.count("1")) for s in strs}

        def dfs(i: int, zeroes: int, ones: int):
            if (i, zeroes, ones) in memo:
                return memo[(i, zeroes, ones)]
            if zeroes < 0 or ones < 0:
                return 0
            if i == len(strs):
                return 0

            skip = dfs(i + 1, zeroes, ones)
            take = 1 + dfs(i + 1, zeroes - counts[strs[i]][0], ones - counts[strs[i]][1])
            memo[(i, zeroes, ones)] = max(skip, take)
            return memo[(i, zeroes, ones)]
        
        return dfs(0, m, n)

            

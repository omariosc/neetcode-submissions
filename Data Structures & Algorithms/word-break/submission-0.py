from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set()
        max_len = 0
        for word in wordDict:
            words.add(word)
            max_len = max(max_len, len(word))

        @cache
        def dfs(cur):
            if cur == len(s):
                return True
            for end in range(cur + 1, min(cur + max_len, len(s)) + 1):
                if s[cur:end] in words and dfs(end):
                    return True
            return False

        return dfs(0)
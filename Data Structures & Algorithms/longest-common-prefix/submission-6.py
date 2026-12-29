class Solution:
    def longestCommonPrefix(self,strs):
        limit=min(map(len,strs))
        for i in range(limit):
            char=strs[0][i]
            for word in strs:
                if word[i]!=char:
                    return strs[0][:i]
        return strs[0][:limit]
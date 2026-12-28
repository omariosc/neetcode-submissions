class Solution:
    def lengthOfLongestSubstring(self,s:str)->int:
        last_seen={}
        l=res=0
        for r,char in enumerate(s):
            l=max(l,last_seen.get(char,-1)+1)
            last_seen[char]=r
            res=max(res,r-l+1)
        return res
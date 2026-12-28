class Solution:
    def characterReplacement(self,s:str,k:int)->int:
        counts=[0]*26
        l=max_freq=res=0
        for r,char in enumerate(s):
            idx=ord(char)-ord('A')
            counts[idx]+=1
            max_freq=max(max_freq,counts[idx])
            while r-l+1-max_freq>k:
                counts[ord(s[l])-ord('A')]-=1
                l+=1
            res=max(res,r-l+1)
        return res
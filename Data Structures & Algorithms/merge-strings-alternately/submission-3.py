class Solution:
    def mergeAlternately(self,word1,word2):
        res=[]
        for a,b in zip(word1,word2):
            res.extend((a,b))
        k=min(len(word1),len(word2))
        res.append(word1[k:])
        res.append(word2[k:])
        return ''.join(res)
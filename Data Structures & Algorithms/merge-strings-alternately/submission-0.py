class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        if len(word1) > len(word2):
            word1, word2 = word2, word1
        for i in range(len(word1)):
            res.append(word1[i])
            res.append(word2[i])
        return "".join(res) + word2[len(word1):]
            

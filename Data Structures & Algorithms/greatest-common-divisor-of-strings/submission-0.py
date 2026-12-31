from math import gcd
class Solution:
    def gcdOfStrings(self,str1,str2):
        k=gcd(len(str1),len(str2))
        for s in (str1,str2):
            for i,char in enumerate(s):
                if char!=str1[i%k]:
                    return ''
        return str1[:k]
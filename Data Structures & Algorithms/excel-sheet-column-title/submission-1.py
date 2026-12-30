class Solution:
    def convertToTitle(self,columnNumber):
        res=[]
        while columnNumber:
            columnNumber-=1
            columnNumber,remainder=divmod(columnNumber,26)
            res.append(chr(ord('A')+remainder))
        return ''.join(reversed(res))
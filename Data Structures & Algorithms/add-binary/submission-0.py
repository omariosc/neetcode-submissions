class Solution:
    def addBinary(self,a,b):
        i,j=len(a)-1,len(b)-1
        carry=0
        res=[]
        while i>=0 or j>=0 or carry:
            x=int(a[i]) if i>=0 else 0
            y=int(b[j]) if j>=0 else 0
            carry,digit=divmod(x+y+carry,2)
            res.append(str(digit))
            i-=1
            j-=1
        return ''.join(reversed(res))
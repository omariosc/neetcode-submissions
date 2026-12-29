class Solution:
    def guessNumber(self,n):
        l,r=1,n
        while l<r:
            m=(l+r)//2
            check=guess(m)
            if check==0:
                return m
            elif check==1:
                l=m+1
            else:
                r=m-1
        return l
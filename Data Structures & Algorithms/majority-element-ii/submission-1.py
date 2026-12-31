class Solution:
    def majorityElement(self,nums):
        a=b=None
        ca=cb=0
        for num in nums:
            if num==a:
                ca+=1
            elif num==b:
                cb+=1
            elif ca==0:
                a,ca=num,1
            elif cb==0:
                b,cb=num,1
            else:
                ca-=1
                cb-=1
        return [x for x in (a,b) if nums.count(x)>len(nums)//3]
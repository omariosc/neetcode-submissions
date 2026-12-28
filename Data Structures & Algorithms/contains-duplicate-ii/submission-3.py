class Solution:
    def containsNearbyDuplicate(self,nums:list[int],k:int)->bool:
        window=set()
        for r,val in enumerate(nums):
            if val in window:
                return True
            window.add(val)
            if len(window)>k:
                window.remove(nums[r-k])
        return False
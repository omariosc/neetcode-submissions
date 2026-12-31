class Solution:
    def isHappy(self,n):
        def next_number(num):
            total=0
            while num:
                num,digit=divmod(num,10)
                total+=digit*digit
            return total
        slow=fast=n
        while True:
            slow=next_number(slow)
            fast=next_number(next_number(fast))
            if slow==fast:
                return slow==1
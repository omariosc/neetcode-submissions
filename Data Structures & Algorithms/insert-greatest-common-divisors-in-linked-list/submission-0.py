from math import gcd
class Solution:
    def insertGreatestCommonDivisors(self,head):
        curr=head
        while curr and curr.next:
            nxt=curr.next
            curr.next=ListNode(gcd(curr.val,nxt.val),nxt)
            curr=nxt
        return head
class Solution:
    def reverseBetween(self,head,left,right):
        dummy=ListNode(0,head)
        before=dummy
        for _ in range(left-1):
            before=before.next
        tail=curr=before.next
        prev=None
        for _ in range(right-left+1):
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        before.next=prev
        tail.next=curr
        return dummy.next
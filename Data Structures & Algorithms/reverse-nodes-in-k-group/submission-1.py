class Solution:
    def reverseKGroup(self,head,k):
        n=0
        curr=head
        while curr:
            n+=1
            curr=curr.next
        dummy=ListNode(0,head)
        before=dummy
        for _ in range(n//k):
            tail=curr=before.next
            prev=None
            for _ in range(k):
                nxt=curr.next
                curr.next=prev
                prev=curr
                curr=nxt
            before.next=prev
            tail.next=curr
            before=tail
        return dummy.next
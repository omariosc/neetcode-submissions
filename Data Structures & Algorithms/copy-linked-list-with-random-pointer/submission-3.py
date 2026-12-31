class Solution:
    def copyRandomList(self,head):
        if not head:
            return None
        curr=head
        while curr:
            copy=Node(curr.val)
            copy.next=curr.next
            curr.next=copy
            curr=copy.next
        curr=head
        while curr:
            copy=curr.next
            copy.random=curr.random.next if curr.random else None
            curr=copy.next
        copy_head=head.next
        curr=head
        while curr:
            copy=curr.next
            curr.next=copy.next
            curr=curr.next
            copy.next=curr.next if curr else None
        return copy_head
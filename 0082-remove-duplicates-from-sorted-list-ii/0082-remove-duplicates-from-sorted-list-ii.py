# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head:
            return head
        temp=head
        prev=None
        while temp and temp.next:
            if temp.val==temp.next.val:
                dup=temp.val
                while temp and temp.val==dup:
                    temp=temp.next
                
                if prev is None:
                    head=temp
                else:
                    prev.next=temp
            else:
                prev=temp
                temp=temp.next
        return head
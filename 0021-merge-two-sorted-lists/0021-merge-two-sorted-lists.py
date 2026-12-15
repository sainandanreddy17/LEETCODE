# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if list1 is None and list2 is None:
            return list1
        if list1 and list2 is None:
            return list1
        if list2 and list1 is None:
            return list2

        dummy=ListNode(-1)
        curr=dummy
        temp1=list1
        temp2=list2
        while temp1 and temp2:
            if temp1.val == temp2.val:
                nn=ListNode(temp1.val)
                curr.next=nn
                curr=nn
                nn=ListNode(temp2.val)
                curr.next=nn
                curr=nn
                temp1=temp1.next
                temp2=temp2.next
            elif temp1.val<temp2.val:
                nn=ListNode(temp1.val)
                curr.next=nn
                curr=nn
                temp1=temp1.next
            else:
                nn=ListNode(temp2.val)
                curr.next=nn
                curr=nn
                temp2=temp2.next
        while temp1:
            nn=ListNode(temp1.val)
            curr.next=nn
            curr=nn
            temp1=temp1.next

        while temp2:
            nn=ListNode(temp2.val)
            curr.next=nn
            curr=nn
            temp2=temp2.next

        return dummy.next
class Solution(object):
    def removeElements(self, head, val):
        if head is None:
            return head

        temp = head
        prev = None

        while temp:
            if temp.val == val:
                if head == temp:
                    head = temp.next
                    temp = head
                else:
                    prev.next = temp.next
                    temp = temp.next
            else:
                prev = temp
                temp = temp.next

        return head
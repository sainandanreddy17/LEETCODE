class Solution(object):
    def swapPairs(self, head):
        if not head or not head.next:
            return head

        temp = head
        prev = None

        while temp and temp.next:
            nxt = temp.next

            temp.next = nxt.next
            nxt.next = temp

            if prev is None:
                head = nxt
            else:
                prev.next = nxt

            prev = temp
            temp = temp.next

        return head
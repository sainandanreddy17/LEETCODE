class Solution(object):
    def removeNthFromEnd(self, head, n):
        leng = 0
        temp = head

        while temp:
            leng += 1
            temp = temp.next

        temp = head
        prev = None
        pos = leng - n

        if pos == 0:
            return head.next

        i = 0
        while i < pos and temp:
            prev = temp
            temp = temp.next
            i += 1

        prev.next = temp.next

        return head
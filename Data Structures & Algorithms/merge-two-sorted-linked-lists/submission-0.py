class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        head1 = list1
        head2 = list2

        nxt1 = head1
        curr1 = head1

        nxt2 = head2
        curr2 = head2

        dummy = ListNode()                    # new
        tail = dummy                          # new

        while curr1 and curr2:                # fixed
            if curr2.val >= curr1.val:        # added .val
                nxt1 = curr1.next
                tail.next = curr1             # was curr1.next = curr2
                curr1 = nxt1
            else:
                nxt2 = curr2.next
                tail.next = curr2             # was curr2.next curr1
                curr2 = nxt2
            tail = tail.next                  # new

        if curr1:                             # new: attach what's left
            tail.next = curr1
        else:
            tail.next = curr2

        return dummy.next                     # new
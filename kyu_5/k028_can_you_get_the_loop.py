"""
Can you get the loop ?

You are given a node that is the beginning of a linked list. This list contains a dangling piece and a loop.
Your objective is to determine the length of the loop.

For example in the following picture the size of the dangling piece is 3 and the loop size is 12:



# Use the `next' attribute to get the following node
node.next
Notes:

do NOT mutate the nodes!
in some cases there can be just a loop, with no dangling piece.
Don't miss dmitry's article in the discussion after you pass the Kata !!
"""


class Node:
    def __init__(self, next_node=None):
        self.next = next_node

    @staticmethod
    def create_chain(tail_length, loop_length):
        loop_start = Node()
        current = loop_start
        for _ in range(loop_length - 1):
            current.next = Node()
            current = current.next
        current.next = loop_start

        if tail_length == 0:
            return loop_start

        head = Node()
        current = head
        for _ in range(tail_length - 1):
            current.next = Node()
            current = current.next
        current.next = loop_start

        return head


def loop_size(inode):
    # find the meeting point inside the loop
    slow = inode
    fast = inode

    while True:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break

    # cycle length
    count = 1
    current = slow.next
    while current != slow:
        current = current.next
        count += 1

    return count


node = Node.create_chain(1, 3)
assert loop_size(node) == 3

node = Node.create_chain(21, 29)
assert loop_size(node) == 29

chain = Node.create_chain(3904, 1087)
assert loop_size(chain) == 1087

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        originalTocopy = {}

        def clone(node):
            if not node:
                return
            copy = Node(node.val)
            originalTocopy[node] = copy
            copy.next = clone(node.next)
            if node.random:
                copy.random = originalTocopy[node.random]
            return copy

        return clone(head)
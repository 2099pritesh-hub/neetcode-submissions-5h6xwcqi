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
            clone(node.next)
            if node.next:
                originalTocopy[node].next = originalTocopy[node.next]
            if node.random:
                originalTocopy[node].random = originalTocopy[node.random]
        
        clone(head)
        return originalTocopy[head] if head else None
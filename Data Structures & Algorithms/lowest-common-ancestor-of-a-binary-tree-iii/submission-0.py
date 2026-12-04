"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        
        def reversePath(node):
            path = []
            while node != None:
                path.append(node)
                node = node.parent
            path.reverse()
            return path
        
        pPath = reversePath(p)
        qPath = reversePath(q)
        # print(pPath)
        # print(qPath)
        par = None
        for i in range(min(len(pPath),len(qPath))):
            if pPath[i]==qPath[i]:
                par = pPath[i]
                continue
            break
        
        return par















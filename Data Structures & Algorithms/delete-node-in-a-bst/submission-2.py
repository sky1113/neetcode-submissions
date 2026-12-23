# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minChild(self, node):
        curr = node
        while curr and curr.left:
            curr = curr.left
        return curr

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root: return None

        if root.val > key:
            root.left = self.deleteNode(root.left, key)
        elif root.val < key:
            root.right = self.deleteNode(root.right, key)
        elif root.val == key:
            # only one child
            if not root.right:
                return root.left
            elif not root.left:
                return root.right
            
            # two children
            if root.right and root.left:
                min_child = self.minChild(root.right)
                root.val = min_child.val
                root.right = self.deleteNode(root.right, min_child.val)

        return root



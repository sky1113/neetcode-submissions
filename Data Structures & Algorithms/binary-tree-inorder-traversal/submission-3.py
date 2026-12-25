# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        result = []
        stack = [root]
        current_node = root

        while stack:
            while current_node.left:
                temp = current_node
                stack.append(current_node)
                current_node = current_node.left
                temp.left = None
            result.append(current_node.val)
            if current_node.right:
                stack.append(current_node.right)
            current_node = stack.pop()
        return result
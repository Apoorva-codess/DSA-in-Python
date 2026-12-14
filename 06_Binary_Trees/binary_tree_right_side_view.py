from collections import deque


class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    def rightSideView(self, root):

        ans = []
        self.reversePostOrder(root, 0, ans)

        return ans

    def reversePostOrder(self, node, level, ans):

        if node is None:
            return

        if len(ans) == level:
            ans.append(node.val)

        if node.right:
            self.reversePostOrder(node.right, level + 1, ans)

        if node.left:
            self.reversePostOrder(node.left, level + 1, ans)


# Create binary tree using level-order input
def create_tree(values):

    if not values or values[0] == "null":
        return None

    root = TreeNode(int(values[0]))
    queue = deque([root])
    i = 1

    while queue and i < len(values):

        node = queue.popleft()

        if i < len(values) and values[i] != "null":
            node.left = TreeNode(int(values[i]))
            queue.append(node.left)

        i += 1

        if i < len(values) and values[i] != "null":
            node.right = TreeNode(int(values[i]))
            queue.append(node.right)

        i += 1

    return root


# User input
values = input("Enter binary tree elements: ").split()

root = create_tree(values)

solution = Solution()

result = solution.rightSideView(root)

print("Right Side View:", result)
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def bst_insert(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    elif val > root.val:
        root.right = bst_insert(root.right, val)
    return root


def bst_search(root, target):
    curr = root
    while curr:
        if target == curr.val:
            return True
        curr = curr.left if target < curr.val else curr.right
    return False
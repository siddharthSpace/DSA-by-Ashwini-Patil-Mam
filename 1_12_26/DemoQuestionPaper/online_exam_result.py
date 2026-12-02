class BSTNode:
    def __init__(self, score):
        self.score = score
        self.left = None
        self.right = None


class ExamScoreBST:
    def __init__(self):
        self.root = None

    # 1. Insert a score into the BST
    def insert(self, score):
        self.root = self._insert_rec(self.root, score)

    def _insert_rec(self, node, score):
        if not node:
            return BSTNode(score)
        if score < node.score:
            node.left = self._insert_rec(node.left, score)
        elif score > node.score:
            node.right = self._insert_rec(node.right, score)
        return node

    # 2. Display scores in ascending order (In-order traversal)
    def display_ascending(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.score)
            self._inorder(node.right, result)

    # 3. Find highest and lowest scores
    def find_min(self):
        if not self.root:
            return None
        curr = self.root
        while curr.left:
            curr = curr.left
        return curr.score

    def find_max(self):
        if not self.root:
            return None
        curr = self.root
        while curr.right:
            curr = curr.right
        return curr.score

    # 4. Count students scoring strictly above 50
    def count_above(self, threshold=50):
        return self._count_above_rec(self.root, threshold)

    def _count_above_rec(self, node, threshold):
        if not node:
            return 0
        count = 1 if node.score > threshold else 0
        return (
            count
            + self._count_above_rec(node.left, threshold)
            + self._count_above_rec(node.right, threshold)
        )

    # 5. Search for a particular score
    def search(self, target):
        curr = self.root
        while curr:
            if target == curr.score:
                return True
            curr = curr.left if target < curr.score else curr.right
        return False

    # 6. Delete a node (e.g., 67)
    def delete(self, score):
        self.root = self._delete_rec(self.root, score)

    def _delete_rec(self, node, score):
        if not node:
            return None
        if score < node.score:
            node.left = self._delete_rec(node.left, score)
        elif score > node.score:
            node.right = self._delete_rec(node.right, score)
        else:
            # Case 1 & 2: 0 or 1 child
            if not node.left:
                return node.right
            if not node.right:
                return node.left

            # Case 3: 2 children -> replace with smallest in right subtree (in-order successor)
            successor = node.right
            while successor.left:
                successor = successor.left
            node.score = successor.score
            node.right = self._delete_rec(node.right, successor.score)
        return node

    # 7. Find average of all scores
    def average_score(self):
        total, count = self._sum_and_count(self.root)
        return total / count if count else 0.0

    def _sum_and_count(self, node):
        if not node:
            return 0, 0
        left_sum, left_cnt = self._sum_and_count(node.left)
        right_sum, right_cnt = self._sum_and_count(node.right)
        return node.score + left_sum + right_sum, 1 + left_cnt + right_cnt


# Running all tasks for the given scores
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
bst = ExamScoreBST()
for s in scores:
    bst.insert(s)

print("1 & 2. Ascending order:", bst.display_ascending())
print("3. Lowest:", bst.find_min(), "| Highest:", bst.find_max())
print("4. Count scoring > 50:", bst.count_above(50))
print("5. Search 73:", bst.search(73), "| Search 50:", bst.search(50))

bst.delete(67)
print("6. After deleting 67 (ascending):", bst.display_ascending())
print("7. Average score:", round(bst.average_score(), 2))
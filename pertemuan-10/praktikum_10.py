class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    def get_height(self, node):
        if node is None:
            return -1
        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        if node is None:
            return 0
        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


def right_rotate(z):
    y = z.left
    t3 = y.right

    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    return y


if __name__ == "__main__":
    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]
    for value in data:
        bst.insert(value)

    print("=== IMPLEMENTASI BINARY SEARCH TREE ===")
    print("Data yang dimasukkan:", data)
    print("Hasil Inorder Traversal:", bst.inorder_traversal())

    print("\n=== PENGUJIAN SEARCH ===")
    print("Pencarian angka 40:", bst.search(40))
    print("Pencarian angka 99:", bst.search(99))

    print("\n=== PENGUJIAN DELETE BST ===")
    bst.delete(20)
    print("Setelah menghapus 20:", bst.inorder_traversal())
    bst.delete(30)
    print("Setelah menghapus 30:", bst.inorder_traversal())
    bst.delete(50)
    print("Setelah menghapus 50:", bst.inorder_traversal())
    print("Root baru:", bst.root.key)

    print("\n=== EKSPERIMEN TINGGI POHON BST ===")
    balanced = BinarySearchTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        balanced.insert(value)

    skewed = BinarySearchTree()
    for value in [10, 20, 30, 40, 50, 60, 70]:
        skewed.insert(value)

    print("BST Balanced:")
    print("Tinggi pohon:", balanced.get_height(balanced.root))
    print(
        "Balance Factor Root:",
        balanced.get_balance_factor(balanced.root)
    )

    print("BST Skewed:")
    print("Tinggi pohon:", skewed.get_height(skewed.root))
    print(
        "Balance Factor Root:",
        skewed.get_balance_factor(skewed.root)
    )

    print("\n=== SIMULASI ROTASI AVL ===")
    print("Tinggi sebelum rotasi:", skewed.get_height(skewed.root))
    new_root = left_rotate(skewed.root)
    print("Root setelah rotasi:", new_root.key)
    print("Tinggi setelah rotasi:", skewed.get_height(new_root))
    print("\n=== PROGRAM SELESAI ===")

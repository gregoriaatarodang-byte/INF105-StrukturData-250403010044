
from custom_queue import LinkedQueue


class TreeNode:
    """Node untuk struktur Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # DFS - Preorder (Root, Left, Right)
    def preorder_traversal(self, node):
        if node is None:
            return []

        return (
            [node.data]
            + self.preorder_traversal(node.left)
            + self.preorder_traversal(node.right)
        )

    # DFS - Inorder (Left, Root, Right)
    def inorder_traversal(self, node):
        if node is None:
            return []

        return (
            self.inorder_traversal(node.left)
            + [node.data]
            + self.inorder_traversal(node.right)
        )

    # DFS - Postorder (Left, Right, Root)
    def postorder_traversal(self, node):
        if node is None:
            return []

        return (
            self.postorder_traversal(node.left)
            + self.postorder_traversal(node.right)
            + [node.data]
        )

    # BFS - Level Order menggunakan LinkedQueue
    def level_order_traversal(self):
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


def build_tree_from_traversal(preorder_list, inorder_list):
    """Membangun Binary Tree dari Preorder dan Inorder."""

    if len(preorder_list) != len(inorder_list):
        raise ValueError("Jumlah data traversal harus sama.")

    if set(preorder_list) != set(inorder_list):
        raise ValueError("Data Preorder dan Inorder harus sama.")

    if len(set(preorder_list)) != len(preorder_list):
        raise ValueError("Data node harus unik.")

    if not preorder_list:
        return None

    root_data = preorder_list[0]
    root = TreeNode(root_data)

    root_index = inorder_list.index(root_data)

    left_inorder = inorder_list[:root_index]
    right_inorder = inorder_list[root_index + 1:]

    left_size = len(left_inorder)

    left_preorder = preorder_list[1:1 + left_size]
    right_preorder = preorder_list[1 + left_size:]

    root.left = build_tree_from_traversal(
        left_preorder, left_inorder
    )

    root.right = build_tree_from_traversal(
        right_preorder, right_inorder
    )

    return root


def calculate_total_size(node):
    """Menghitung total ukuran file dengan Postorder."""

    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    current_size = node.data[1] if isinstance(node.data, tuple) else 0

    return left_size + right_size + current_size


def print_tree(node, level=0):
    """Menampilkan struktur pohon."""

    if node is None:
        return

    print_tree(node.right, level + 1)
    print("    " * level + str(node.data))
    print_tree(node.left, level + 1)


def main():
    # Membuat Binary Tree
    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')
    tree.root.right.right = TreeNode('F')

    print("=== STRUKTUR BINARY TREE ===")
    print_tree(tree.root)

    print("\n=== PROPERTI STRUKTURAL ===")
    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Node:", tree.count_nodes(tree.root))
    print("Jumlah Daun:", tree.count_leaves(tree.root))

    print("\n=== DFS TRAVERSAL ===")
    print("Preorder:", tree.preorder_traversal(tree.root))
    print("Inorder:", tree.inorder_traversal(tree.root))
    print("Postorder:", tree.postorder_traversal(tree.root))

    print("\n=== BFS TRAVERSAL ===")
    print("Level Order:", tree.level_order_traversal())

    print("\n=== REKONSTRUKSI BINARY TREE ===")
    preorder = ['A', 'B', 'D', 'E', 'C', 'F']
    inorder = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        preorder, inorder
    )

    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = reconstructed_root

    print(
        "Hasil Postorder:",
        reconstructed_tree.postorder_traversal(
            reconstructed_tree.root
        )
    )


if __name__ == "__main__":
    main()

from custom_queue import LinkedQueue


# ==========================================
# 1. CLASS TREE NODE
# ==========================================

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ==========================================
# 2. CLASS BINARY TREE
# ==========================================

class BinaryTree:
    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    def get_height(self, node):
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # DFS PREORDER
    def preorder_traversal(self, node):
        if node is None:
            return []

        return (
            [node.data]
            + self.preorder_traversal(node.left)
            + self.preorder_traversal(node.right)
        )

    # DFS INORDER
    def inorder_traversal(self, node):
        if node is None:
            return []

        return (
            self.inorder_traversal(node.left)
            + [node.data]
            + self.inorder_traversal(node.right)
        )

    # DFS POSTORDER
    def postorder_traversal(self, node):
        if node is None:
            return []

        return (
            self.postorder_traversal(node.left)
            + self.postorder_traversal(node.right)
            + [node.data]
        )

    # BFS LEVEL ORDER
    def level_order_traversal(self):
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# ==========================================
# 3. MENAMPILKAN STRUKTUR BINARY TREE
# ==========================================

def print_tree(node):
    if node is None:
        print("(Pohon kosong)")
        return

    # Tampilan untuk struktur pohon praktikum
    left = node.left
    right = node.right

    print("        " + str(node.data))

    if left is not None or right is not None:
        left_line = "/" if left is not None else " "
        right_line = "\\" if right is not None else " "
        print("       " + left_line + " " + right_line)

    left_data = str(left.data) if left else ""
    right_data = str(right.data) if right else ""

    print("      " + left_data + "   " + right_data)

    if (left and (left.left or left.right)) or (
        right and (right.left or right.right)
    ):
        branch_left = "/" if left and left.left else " "
        branch_middle = "\\" if left and left.right else " "
        branch_right = "\\" if right and right.right else " "

        print("     " + branch_left + " " + branch_middle + "   " + branch_right)

    leaf_left = str(left.left.data) if left and left.left else ""
    leaf_middle = str(left.right.data) if left and left.right else ""
    leaf_right = str(right.right.data) if right and right.right else ""

    print("    " + leaf_left + "   " + leaf_middle + "   " + leaf_right)


# ==========================================
# 4. REKONSTRUKSI BINARY TREE
# ==========================================

def build_tree_from_traversal(preorder_list, inorder_list):

    if len(preorder_list) != len(inorder_list):
        raise ValueError("Jumlah data traversal harus sama.")

    if set(preorder_list) != set(inorder_list):
        raise ValueError("Data traversal tidak cocok.")

    if len(set(preorder_list)) != len(preorder_list):
        raise ValueError("Data node harus unik.")

    if not preorder_list:
        return None

    root_data = preorder_list[0]
    root = TreeNode(root_data)

    root_index = inorder_list.index(root_data)

    left_inorder = inorder_list[:root_index]
    right_inorder = inorder_list[root_index + 1:]

    left_size = len(left_inorder)

    left_preorder = preorder_list[1:1 + left_size]
    right_preorder = preorder_list[1 + left_size:]

    root.left = build_tree_from_traversal(
        left_preorder, left_inorder
    )

    root.right = build_tree_from_traversal(
        right_preorder, right_inorder
    )

    return root


# ==========================================
# 5. MENGHITUNG TOTAL UKURAN DIREKTORI
# ==========================================

def calculate_total_size(node):

    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    current_size = (
        node.data[1]
        if isinstance(node.data, tuple)
        else 0
    )

    return left_size + right_size + current_size


# ==========================================
# 6. PROGRAM UTAMA
# ==========================================

def main():

    # Membuat Binary Tree
    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    tree.root.right.right = TreeNode('F')

    print("=== STRUKTUR BINARY TREE ===")
    print_tree(tree.root)

    print("\n=== PROPERTI STRUKTURAL ===")
    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Simpul:", tree.count_nodes(tree.root))
    print("Jumlah Daun:", tree.count_leaves(tree.root))

    print("\n=== DFS TRAVERSAL ===")
    print("Preorder:", tree.preorder_traversal(tree.root))
    print("Inorder:", tree.inorder_traversal(tree.root))
    print("Postorder:", tree.postorder_traversal(tree.root))

    print("\n=== BFS TRAVERSAL ===")
    print("Level Order:", tree.level_order_traversal())

    # Rekonstruksi pohon
    print("\n=== REKONSTRUKSI BINARY TREE ===")

    preorder = ['A', 'B', 'D', 'E', 'C', 'F']
    inorder = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        preorder, inorder
    )

    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = reconstructed_root

    print(
        "Hasil Postorder:",
        reconstructed_tree.postorder_traversal(
            reconstructed_tree.root
        )
    )

    # Studi kasus direktori
    print("\n=== PERHITUNGAN UKURAN DIREKTORI ===")

    root = TreeNode(("Root", 0))
    root.left = TreeNode(("Dokumen", 0))
    root.right = TreeNode(("Media", 0))

    root.left.left = TreeNode(("Skripsi.pdf", 2400))
    root.left.right = TreeNode(("Laporan.docx", 600))

    root.right.left = TreeNode(("Video_Demo.mp4", 15000))

    total_size = calculate_total_size(root)

    print("Total Ukuran Direktori:", total_size, "KB")


if __name__ == "__main__":
    main()

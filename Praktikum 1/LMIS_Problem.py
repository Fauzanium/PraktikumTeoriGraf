class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = []


def build_tree(seq):
    root = Node()

    def expand(parent, start_index, parent_value):
        for i in range(start_index, len(seq)):
            if parent_value is None or seq[i] > parent_value:
                child = Node(seq[i])
                parent.children.append(child)
                expand(child, i + 1, seq[i])

    expand(root, 0, None)
    return root


def count_vertices(node):
    return 1 + sum(count_vertices(child) for child in node.children)


def find_lmis(root):
    all_paths = []

    def dfs(node, path):
        if node.value is not None:
            path = path + [node.value]
        if not node.children:
            if path:
                all_paths.append(path)
            return
        for child in node.children:
            dfs(child, path)

    dfs(root, [])
    max_len = max((len(p) for p in all_paths), default=0)
    longest = [p for p in all_paths if len(p) == max_len]
    return max_len, longest


def main():
    seq = [4, 1, 13, 7, 0, 2, 8, 11, 3]
    root = build_tree(seq)
    vertices = count_vertices(root)
    edges = vertices - 1
    max_len, results = find_lmis(root)

    print(f"Urutan bilangan : {seq}")
    print(f"Jumlah vertex   : {vertices}")
    print(f"Jumlah edge     : {edges} (sesuai Teorema 2-2: e = v - 1)")
    print(f"Panjang LMIS    : {max_len}")
    print("Hasil LMIS:")
    for path in results:
        print(" -> ".join(map(str, path)))


if __name__ == "__main__":
    main()
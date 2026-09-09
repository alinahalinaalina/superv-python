import sys


class Node:
    __slots__ = ("key", "priority", "left", "right")

    def __init__(self, key, priority):
        self.key = key
        self.priority = priority
        self.left = None
        self.right = None


class Treap:
    def __init__(self):
        self.seed = 0x9E3779B9

    def _priority(self):
        self.seed ^= (self.seed << 13) & 0xFFFFFFFF
        self.seed ^= self.seed >> 17
        self.seed ^= (self.seed << 5) & 0xFFFFFFFF
        return self.seed & 0xFFFFFFFF

    def new_node(self, key):
        return Node(key, self._priority())

    @staticmethod
    def _merge(left, right):
        if left is None:
            return right
        if right is None:
            return left
        if left.priority > right.priority:
            left.right = Treap._merge(left.right, right)
            return left
        right.left = Treap._merge(left, right.left)
        return right

    @staticmethod
    def insert(root, node):
        if root is None:
            return node
        if node.priority > root.priority:
            node.left, node.right = Treap._split(root, node.key)
            return node
        if node.key < root.key:
            root.left = Treap.insert(root.left, node)
        else:
            root.right = Treap.insert(root.right, node)
        return root

    @staticmethod
    def _split(root, key):
        if root is None:
            return None, None
        if root.key < key:
            left, right = Treap._split(root.right, key)
            root.right = left
            return root, right
        left, right = Treap._split(root.left, key)
        root.left = right
        return left, root

    @staticmethod
    def erase(root, key):
        if root is None:
            return None
        if key == root.key:
            result = Treap._merge(root.left, root.right)
            root.left = None
            root.right = None
            return result
        if key < root.key:
            root.left = Treap.erase(root.left, key)
        else:
            root.right = Treap.erase(root.right, key)
        return root

    @staticmethod
    def minimum(root):
        while root.left is not None:
            root = root.left
        return root

    @staticmethod
    def maximum(root):
        while root.right is not None:
            root = root.right
        return root


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    position = 0
    n, m, q = data[position:position + 3]
    position += 3

    colours = [0] * n
    prettiness = [0] * n
    treap = Treap()
    colour_roots = [None] * m
    pen_nodes = [None] * n

    for pen_id in range(n):
        colour, value = data[position:position + 2]
        position += 2
        colour -= 1
        colours[pen_id] = colour
        prettiness[pen_id] = value
        node = treap.new_node((value, pen_id))
        pen_nodes[pen_id] = node
        colour_roots[colour] = treap.insert(colour_roots[colour], node)

    best_id = [-1] * m
    best_set = None
    unused_set = None
    global_nodes = [treap.new_node((0, pen_id)) for pen_id in range(n)]
    total_best = 0

    for colour in range(m):
        best = treap.maximum(colour_roots[colour])
        pen_id = best.key[1]
        best_id[colour] = pen_id
        global_nodes[pen_id].key = best.key
        best_set = treap.insert(best_set, global_nodes[pen_id])
        total_best += best.key[0]

    for pen_id in range(n):
        colour = colours[pen_id]
        if best_id[colour] != pen_id:
            global_nodes[pen_id].key = (prettiness[pen_id], pen_id)
            unused_set = treap.insert(unused_set, global_nodes[pen_id])

    def remove_best(colour):
        nonlocal best_set, total_best
        pen_id = best_id[colour]
        key = (prettiness[pen_id], pen_id)
        best_set = treap.erase(best_set, key)
        total_best -= prettiness[pen_id]

    def remove_unused(pen_id):
        nonlocal unused_set
        unused_set = treap.erase(unused_set, (prettiness[pen_id], pen_id))

    def add_best(colour):
        nonlocal best_set, total_best
        best = treap.maximum(colour_roots[colour])
        pen_id = best.key[1]
        best_id[colour] = pen_id
        global_nodes[pen_id].key = best.key
        best_set = treap.insert(best_set, global_nodes[pen_id])
        total_best += best.key[0]

    def answer():
        result = total_best
        if unused_set is not None:
            weakest = treap.minimum(best_set).key[0]
            candidate = total_best - weakest + treap.maximum(unused_set).key[0]
            result = max(result, candidate)
        return result

    output = [str(answer())]
    for _ in range(q):
        change_type, pen_id, new_value = data[position:position + 3]
        position += 3
        pen_id -= 1
        old_colour = colours[pen_id]

        if change_type == 1:
            new_colour = new_value - 1
            if new_colour != old_colour:
                remove_best(old_colour)
                remove_best(new_colour)
                if best_id[old_colour] != pen_id:
                    remove_unused(pen_id)

                old_node = pen_nodes[pen_id]
                colour_roots[old_colour] = treap.erase(
                    colour_roots[old_colour], old_node.key
                )
                colour_roots[new_colour] = treap.insert(
                    colour_roots[new_colour], old_node
                )
                colours[pen_id] = new_colour

                add_best(old_colour)
                add_best(new_colour)
                for colour in (old_colour, new_colour):
                    best_pen = best_id[colour]
                    if best_pen != pen_id:
                        global_nodes[pen_id].key = (prettiness[pen_id], pen_id)
                        unused_set = treap.insert(unused_set, global_nodes[pen_id])
        else:
            old_value = prettiness[pen_id]
            if best_id[old_colour] == pen_id:
                remove_best(old_colour)
            else:
                remove_unused(pen_id)

            node = pen_nodes[pen_id]
            colour_roots[old_colour] = treap.erase(
                colour_roots[old_colour], node.key
            )
            prettiness[pen_id] = new_value
            node.key = (new_value, pen_id)
            colour_roots[old_colour] = treap.insert(colour_roots[old_colour], node)
            add_best(old_colour)
            if best_id[old_colour] != pen_id:
                global_nodes[pen_id].key = (new_value, pen_id)
                unused_set = treap.insert(unused_set, global_nodes[pen_id])

        output.append(str(answer()))

    sys.stdout.write("\n".join(output))


if __name__ == "__main__":
    solve()
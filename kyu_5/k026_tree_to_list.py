"""
Tree to list

Given the root of a tree with an arbitrary number of child nodes, return a list containing the nodes' data in
breadth-first order (left to right, top to bottom).

Child nodes are stored in a list. An empty tree is represented by an empty list.

Example:

           1
          / \
         2   3  -> [1,2,3,4,5,6,7]
        /|\\   \
       4 5 6   7
"""


class Node:
    def __init__(self, data, child_nodes=None):
        self.data = data
        self.child_nodes = [] if child_nodes is None else child_nodes


def tree_to_list(tree_root):
    if not tree_root:
        return []

    result = []
    queue = [tree_root]

    for node in queue:
        result.append(node.data)
        queue += node.child_nodes

    return result


assert tree_to_list([]) == []
assert tree_to_list(Node(1, [Node(2, [Node(3), Node(4), Node(5)]), Node(3, [Node(7)])])) == [1, 2, 3, 3, 4, 5, 7]
assert tree_to_list(Node(1, [Node(2, [Node(3), Node(4)]), Node(5, [Node(6)]), Node(7)])) == [1, 2, 5, 7, 3, 4, 6]
assert tree_to_list(Node(1, [Node('a', [Node('A'), Node('B')]), Node('b', [Node('C'), Node('D', [Node(None)])])])) == [
    1, 'a', 'b', 'A', 'B', 'C', 'D', None]
assert tree_to_list(Node('H', [Node('e', [Node('l'), Node('o', [Node('w'), Node('!')])]), Node('l')])) == ['H', 'e',
                                                                                                           'l', 'l',
                                                                                                           'o', 'w',
                                                                                                           '!']

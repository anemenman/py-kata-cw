"""
Binary search tree validation

A binary search tree is a binary tree that is ordered. This means that if you were to convert the tree to an array
using an in-order traversal, the array would be in sorted order. The benefit gained by this ordering is that when the
tree is balanced, searching is a logarithmic time operation, since each node you look at that isn't the one you're
searching for lets you discard half of the tree.

If you haven't worked with binary trees before or don't understand what a traversal is, you can learn more about that
here: https://www.codewars.com/kata/binary-tree-traversal.

In this kata, you will write a function that will validate that a given binary tree is a binary search tree. The sort
order is not predefined so it should work with either.

These are valid binary search trees:

    5
   / \
  2   7
 / \\   \
1   3   9


  7
 / \
9   2
while these are not:

  1
 / \
2   3


  5
 / \
2   9
 \
  7
There are several different approaches you can take to solve this kata. If you're not as comfortable with recursion I'd
recommend practicing that.

Note: no test case tree will contain duplicate numbers.
"""


# this is here for your documentation / type hints.
# the tests will use their own definition of T
class T:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_bst(node: T | None) -> bool:
    vals = []

    def inorder(n: T | None):
        if n:
            inorder(n.left)
            vals.append(n.value)
            inorder(n.right)

    inorder(node)

    # A list is valid if it matches the sorted version
    # (by age or in descending order)
    return vals == sorted(vals) or vals == sorted(vals, reverse=True)


assert is_bst(T(5, T(2, T(1), T(3)), T(7, None, T(9)))) == True
assert is_bst(T(7, T(9), T(2))) == True
assert is_bst(T(1, T(2), T(3))) == False
assert is_bst(T(5, T(2, None, T(7)), T(9))) == False

assert is_bst(None) == True

assert is_bst(T(5)) == True

assert is_bst(T(5, T(4))) == True
assert is_bst(T(5, None, T(4))) == True

assert is_bst(T(5, T(4, T(3, T(2, T(1, T(-1, T(-5000)))))))) == True
assert is_bst(T(5, None, T(4, None, T(3, None, T(2, None, T(1, None, T(-1, None, T(-5000)))))))) == True
assert is_bst(T(5, T(4, T(3, T(2, T(1, T(7))))))) == False
assert is_bst(T(5, None, T(4, None, T(3, None, T(2, None, T(1, None, T(7))))))) == False

assert is_bst(T(50, T(30, None, T(40, T(20), T(45))))) == False
assert is_bst(T(50, None, T(30, T(40, T(45), T(20))))) == False
assert is_bst(T(50, None, T(70, T(60, T(55), T(75))))) == False
assert is_bst(T(50, T(70, None, T(60, T(75), T(55))))) == False

assert is_bst(
    T(500, T(100, T(50, None, T(75)), T(150, T(125))), T(900, T(800, T(700)), T(1000, None, T(1100))))) == True
assert is_bst(
    T(500, T(900, T(1000, T(1100), T(800, None, T(700))), T(100, T(150, None, T(125)), T(50, T(75)))))) == False

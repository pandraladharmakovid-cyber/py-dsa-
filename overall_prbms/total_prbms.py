
# PROBLEM 1 - Anagram

def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    a = ["" for _ in range(len(s1))]
    b = ["" for _ in range(len(s2))]

    for i in range(len(s1)):
        a[i] = s1[i]

    for i in range(len(s2)):
        b[i] = s2[i]

    a.sort()
    b.sort()

    for i in range(len(a)):
        if a[i] != b[i]:
            return False

    return True


s = "hello"
s2 = "olleh"
print(is_anagram(s, s2))



# PROBLEM 2 - Equilibrium Index


def equilibrium_index(arr):
    total_sum = sum(arr)
    left_sum = 0

    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]

        if left_sum == right_sum:
            return i

        left_sum += arr[i]

    return -1


numbers = [-7, 1, 5, 2, -4, 3, 0]
print(equilibrium_index(numbers))


# PROBLEM 3 - Range Sum Using Prefix Sum


def build_prefix_sum(numbers):
    prefix = []
    total = 0

    for number in numbers:
        total += number
        prefix.append(total)

    return prefix


def range_sum(prefix, left, right):
    if left == 0:
        return prefix[right]

    return prefix[right] - prefix[left - 1]


numbers = [3, 1, 4, 1, 5, 9, 2, 6]
prefix = build_prefix_sum(numbers)

print(range_sum(prefix, 2, 6))



# PROBLEM 4 - Build Prefix Sum Array

def build_prefix_sum(arr):
    prefix = [0] * len(arr)

    if len(arr) == 0:
        return prefix

    prefix[0] = arr[0]

    for i in range(1, len(arr)):
        prefix[i] = prefix[i - 1] + arr[i]

    return prefix


numbers = [3, 1, 4, 1, 5, 9, 2, 6]
prefix = build_prefix_sum(numbers)

print(prefix)



# PROBLEM 5 - Maximum of Subarrays


def maxofsubarray(a, k):
    li = []

    for i in range(k, len(a) + 1):
        li.append(maximum(a, i - k, i))

    return li


def maximum(a, st, end):
    max_value = a[st]

    for i in range(st, end):
        if max_value < a[i]:
            max_value = a[i]

    return max_value


a = [1, 3, -1, -3, 5, 3, 6, 7]
print(maxofsubarray(a, 3))



# PROBLEM 6 - Pair Sum


def pairsum(a, el):
    l = 0
    r = len(a) - 1
    ar = []

    for i in range(len(a) // 2):
        if a[l] + a[r] == el:
            ar = ar + [l, r]

        l += 1
        r -= 1

    return ar


n = int(input())
a = list(map(int, input().split()))[:n]
el = int(input())

b = pairsum(a, el)

for i in range(0, len(b), 2):
    print(f"[{b[i]},{b[i + 1]}]")



# PROBLEM 7 - Reverse Array


def reverse(a):
    l = 0
    r = len(a) - 1

    while l < r:
        temp = a[l]
        a[l] = a[r]
        a[r] = temp

        l += 1
        r -= 1

    return a


n = int(input())
a = list(map(int, input().split()))[:n]

print(reverse(a))



# PROBLEM 8 - Pair Sum


def pairsum(a, el):
    l = 0
    r = len(a) - 1
    ar = []

    for i in range(len(a) // 2):
        if a[l] + a[r] == el:
            ar = ar + [l, r]

        l += 1
        r -= 1

    return ar


n = int(input())
a = list(map(int, input().split()))[:n]
el = int(input())

b = pairsum(a, el)

for i in range(0, len(b), 2):
    print(f"[{b[i]},{b[i + 1]}]")



# PROBLEM 9 - Pair Sum - Return First Pair


def pairsum(a, el):
    l = 0
    r = len(a) - 1

    for i in range(len(a) // 2):
        if a[l] + a[r] == el:
            return [l, r]

        l += 1
        r -= 1

    return [-1, -1]


n = int(input())
a = list(map(int, input().split()))[:n]
el = int(input())

print(pairsum(a, el))



# PROBLEM 10 - Linear Search - All Occurrences


def linearsearch(a, el):
    ar = []

    for i in range(len(a)):
        if a[i] == el:
            ar = apnd(ar, i)

    print(ar)


def apnd(a, el):
    ar = [0 for _ in range(len(a) + 1)]

    for i in range(len(a)):
        ar[i] = a[i]

    ar[-1] = el

    return ar


n = int(input())
ar = list(map(int, input().split()))[:n]
el = int(input())

linearsearch(ar, el)



# PROBLEM 11 - Linear Search - First Occurrence


def linearsearch(arr, ele):
    for i in range(len(arr)):
        if arr[i] == ele:
            print(f"element {ele} is found at index {i}")
            return

    print(f"element {ele} is not found")


n = int(input())
arr = list(map(int, input().split()))[:n]
ele = int(input())

linearsearch(arr, ele)



# PROBLEM 12 - Find Minimum Element


def find_minimum(arr):
    if len(arr) == 0:
        return -1

    minimum = arr[0]

    for i in range(1, len(arr)):
        if arr[i] < minimum:
            minimum = arr[i]

    return minimum


n = int(input())
arr = list(map(int, input().split()))[:n]

print(find_minimum(arr))

# PROBLEM 13 - Find Maximum Element


def find_maximum(arr):
    if len(arr) == 0:
        return -1

    maximum = arr[0]

    for i in range(1, len(arr)):
        if arr[i] > maximum:
            maximum = arr[i]

    return maximum


n = int(input())
arr = list(map(int, input().split()))[:n]

print(find_maximum(arr))



# PROBLEM 14 - Count Occurrences of an Element


def count_occurrences(arr, element):
    count = 0

    for i in range(len(arr)):
        if arr[i] == element:
            count += 1

    return count


n = int(input())
arr = list(map(int, input().split()))[:n]
element = int(input())

print(count_occurrences(arr, element))


from enum import Enum
from typing import List, Optional


class Color(Enum):
    RED = 1
    BLACK = 2


class RBNode:
    def __init__(
        self,
        key: int,
        color: Color = Color.RED,
        left: Optional["RBNode"] = None,
        right: Optional["RBNode"] = None,
        parent: Optional["RBNode"] = None,
    ):
        self.key = key
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent

    def __repr__(self) -> str:
        c = "R" if self.color == Color.RED else "B"
        return f"{self.key}({c})"


class RedBlackTree:
    def __init__(self):
        # Shared sentinel NIL node to simplify boundary checks
        self.NIL = RBNode(key=0, color=Color.BLACK)
        self.root = self.NIL

    # ------------------------------------------------------------------
    # Search & Traversal Helpers
    # ------------------------------------------------------------------

    def search(self, key: int) -> Optional[RBNode]:
        """Returns the node with the given key, or None if not found."""
        curr = self.root
        while curr != self.NIL:
            if key == curr.key:
                return curr
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return None

    def minimum(self, node: RBNode) -> RBNode:
        """Returns the node with the smallest key in the given subtree."""
        while node.left != self.NIL:
            node = node.left
        return node

    def maximum(self, node: RBNode) -> RBNode:
        """Returns the node with the largest key in the given subtree."""
        while node.right != self.NIL:
            node = node.right
        return node

    def inorder_traversal(self) -> List[int]:
        """Returns all keys in sorted order."""
        result: List[int] = []

        def _inorder(node: RBNode) -> None:
            if node != self.NIL:
                _inorder(node.left)
                result.append(node.key)
                _inorder(node.right)

        _inorder(self.root)
        return result

    # ------------------------------------------------------------------
    # Rotations
    # ------------------------------------------------------------------

    def left_rotate(self, x: RBNode) -> None:
        """Performs a left rotation around node x."""
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x: RBNode) -> None:
        """Performs a right rotation around node x."""
        y = x.left
        x.left = y.right

        if y.right != self.NIL:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    # ------------------------------------------------------------------
    # Insertion & Rebalancing
    # ------------------------------------------------------------------

    def insert(self, key: int) -> None:
        """Inserts a new key and restores Red-Black Tree properties."""
        new_node = RBNode(
            key=key,
            color=Color.RED,
            left=self.NIL,
            right=self.NIL,
            parent=None,
        )

        parent: Optional[RBNode] = None
        curr = self.root

        while curr != self.NIL:
            parent = curr
            if new_node.key < curr.key:
                curr = curr.left
            elif new_node.key > curr.key:
                curr = curr.right
            else:
                # Duplicate keys ignored
                return

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif new_node.key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        # If new node is root, color it black and finish
        if new_node.parent is None:
            new_node.color = Color.BLACK
            return

        # If grandparent is None, no violation is possible
        if new_node.parent.parent is None:
            return

        self._fix_insert(new_node)

    def _fix_insert(self, k: RBNode) -> None:
        """Fixes red-red violations after insertion."""
        while k.parent is not None and k.parent.color == Color.RED:
            grandparent = k.parent.parent

            if k.parent == grandparent.right:
                uncle = grandparent.left

                # Case 1: Uncle is RED -> recolor and move up
                if uncle.color == Color.RED:
                    uncle.color = Color.BLACK
                    k.parent.color = Color.BLACK
                    grandparent.color = Color.RED
                    k = grandparent
                else:
                    # Case 2: k is left child -> right rotate parent
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)

                    # Case 3: k is right child -> recolor and left rotate grandparent
                    k.parent.color = Color.BLACK
                    grandparent.color = Color.RED
                    self.left_rotate(grandparent)
            else:
                uncle = grandparent.right

                # Mirror Case 1: Uncle is RED
                if uncle.color == Color.RED:
                    uncle.color = Color.BLACK
                    k.parent.color = Color.BLACK
                    grandparent.color = Color.RED
                    k = grandparent
                else:
                    # Mirror Case 2: k is right child -> left rotate parent
                    if k == k.parent.right:
                        k = k.parent
                        self.left_rotate(k)

                    # Mirror Case 3: k is left child -> recolor and right rotate grandparent
                    k.parent.color = Color.BLACK
                    grandparent.color = Color.RED
                    self.right_rotate(grandparent)

            if k == self.root:
                break

        self.root.color = Color.BLACK

    # ------------------------------------------------------------------
    # Deletion & Rebalancing
    # ------------------------------------------------------------------

    def _transplant(self, u: RBNode, v: RBNode) -> None:
        """Replaces subtree rooted at u with subtree rooted at v."""
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key: int) -> bool:
        """Deletes a key from the tree. Returns True if deleted, False if not found."""
        z = self.search(key)
        if z is None:
            return False

        y = z
        y_original_color = y.color

        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            # Find in-order successor
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right

            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == Color.BLACK:
            self._fix_delete(x)

        return True

    def _fix_delete(self, x: RBNode) -> None:
        """Restores black-height and red-black invariants after deletion."""
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                sibling = x.parent.right

                # Case 1: Sibling is RED
                if sibling.color == Color.RED:
                    sibling.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.left_rotate(x.parent)
                    sibling = x.parent.right

                # Case 2: Sibling's children are both BLACK
                if (
                    sibling.left.color == Color.BLACK
                    and sibling.right.color == Color.BLACK
                ):
                    sibling.color = Color.RED
                    x = x.parent
                else:
                    # Case 3: Sibling's right child is BLACK, left is RED
                    if sibling.right.color == Color.BLACK:
                        sibling.left.color = Color.BLACK
                        sibling.color = Color.RED
                        self.right_rotate(sibling)
                        sibling = x.parent.right

                    # Case 4: Sibling's right child is RED
                    sibling.color = x.parent.color
                    x.parent.color = Color.BLACK
                    sibling.right.color = Color.BLACK
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                sibling = x.parent.left

                # Mirror Case 1: Sibling is RED
                if sibling.color == Color.RED:
                    sibling.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.right_rotate(x.parent)
                    sibling = x.parent.left

                # Mirror Case 2: Sibling's children are both BLACK
                if (
                    sibling.right.color == Color.BLACK
                    and sibling.left.color == Color.BLACK
                ):
                    sibling.color = Color.RED
                    x = x.parent
                else:
                    # Mirror Case 3: Sibling's left child is BLACK, right is RED
                    if sibling.left.color == Color.BLACK:
                        sibling.right.color = Color.BLACK
                        sibling.color = Color.RED
                        self.left_rotate(sibling)
                        sibling = x.parent.left

                    # Mirror Case 4: Sibling's left child is RED
                    sibling.color = x.parent.color
                    x.parent.color = Color.BLACK
                    sibling.left.color = Color.BLACK
                    self.right_rotate(x.parent)
                    x = self.root

        x.color = Color.BLACK

    # ------------------------------------------------------------------
    # Validation & Debugging
    # ------------------------------------------------------------------

    def validate(self) -> bool:
        """Verifies all 5 Red-Black Tree invariants."""
        if self.root == self.NIL:
            return True
        if self.root.color != Color.BLACK:
            return False

        def _check(node: RBNode) -> int:
            if node == self.NIL:
                return 1

            # Check no consecutive red nodes
            if node.color == Color.RED:
                if (
                    node.left.color == Color.RED
                    or node.right.color == Color.RED
                ):
                    raise ValueError(f"Red-Red violation at node {node.key}")

            left_bh = _check(node.left)
            right_bh = _check(node.right)

            if left_bh != right_bh:
                raise ValueError(f"Black-height mismatch at node {node.key}")

            return left_bh + (1 if node.color == Color.BLACK else 0)

        _check(self.root)
        return True

    def print_tree(self) -> None:
        """Prints the tree structure sideways."""
        def _print(node: RBNode, indent: str, is_right: bool) -> None:
            if node != self.NIL:
                _print(node.right, indent + ("        " if is_right else " |      "), True)
                branch = " /---- " if is_right else " \\---- "
                print(indent + branch + repr(node))
                _print(node.left, indent + (" |      " if is_right else "        "), False)

        if self.root == self.NIL:
            print("<empty tree>")
        else:
            _print(self.root, "", True)


# ----------------------------------------------------------------------
# Example Usage & Verification
# ----------------------------------------------------------------------
if __name__ == "__main__":
    rbt = RedBlackTree()
    values = [20, 15, 25, 10, 5, 1, 30, 35, 40, 22, 18, 12]

    for val in values:
        rbt.insert(val)

    print("In-order after inserts:", rbt.inorder_traversal())
    print("Tree valid:", rbt.validate())
    print("\nTree structure:")
    rbt.print_tree()

    for target in [15, 20, 1]:
        rbt.delete(target)
        assert rbt.validate(), f"Invariant broken after deleting {target}"

    print("\nIn-order after deleting 15, 20, 1:", rbt.inorder_traversal())
    print("Tree valid:", rbt.validate())


# PROBLEM 15 - Check for Duplicates in an Array


def has_duplicates(arr):
    seen = set()

    for element in arr:
        if element in seen:
            return True

        seen.add(element)

    return False


n = int(input())
arr = list(map(int, input().split()))[:n]

if has_duplicates(arr):
    print("true")
else:
    print("false")


# PROBLEM 16 - Find Second Largest Element


def second_largest(arr):
    if len(arr) < 2:
        return -1

    largest = float('-inf')
    second = float('-inf')

    for element in arr:
        if element > largest:
            second = largest
            largest = element
        elif element > second and element != largest:
            second = element

    if second == float('-inf'):
        return -1

    return second


n = int(input())
arr = list(map(int, input().split()))[:n]

print(second_largest(arr))


# PROBLEM 17 - Sum of Digits of a Number


def sum_of_digits(number):
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


number = int(input())

print(sum_of_digits(number))

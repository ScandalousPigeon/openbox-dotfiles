"""Example implementation of a Binary Search Tree."""


class Object:
    def __init__(self, val):
        """Object used as a BSTNode's value."""
        self.val = val

class BSTNode:
    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None

    def insert(self, val):
        if not self.val:
            self.val = val
        if self.val == val:
            return
        if val < self.val:
            if not self.left:
                self.left = BSTNode(val)
            else:
                return self.insert(val)
        if val > self.val:
            if not self.right:
                self.right = BSTNode(val)
            else:
                return self.insert(val)
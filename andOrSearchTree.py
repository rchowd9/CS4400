class LeafNode:
    """Leaf node stores a boolean value."""
    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class AndNode:
    """Internal node for logical AND."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def __call__(self):
        return self.left() and self.right()

class OrNode:
    """Internal node for logical OR."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def __call__(self):
        return self.left() or self.right()

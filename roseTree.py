class RoseTree:

    # a. (5 marks)
    def __init__(self, tree):
        """
        Initialize the RoseTree with the given tree structure.
        The tree is represented as a tuple with a root node and a list of subtrees.
        """
        self.root = tree[0]
        self.children = [RoseTree(child) for child in tree[1]]

    def __getitem__(self, xs):
        """
        Retrieve a node based on a list of indices.
        xs: List of integers representing the path to the desired node.
        """
        if not xs:
            return self.root
        if xs[0] < 0 or xs[0] >= len(self.children):
            raise IndexError("index out of bounds")
        return self.children[xs[0]].__getitem__(xs[1:])

    # b. (5 marks)
    def __iter__(self):
        """
        Initialize the iterator for depth-first traversal of the tree.
        """
        self.stack = [self]
        return self

    def __next__(self):
        """
        Perform depth-first traversal and return the next node.
        """
        if not self.stack:
            raise StopIteration
        current = self.stack.pop()
        self.stack.extend(reversed(current.children))
        return current.root


# Example tree
rt = ('a', [ ('b', [])
           , ('c', [ ('d', [])
                   , ('e', [])
                   , ('f', [])
                   , ('g', [])
                   ])
           , ('h', [ ('i', [])
                   ])
           ]
     )

if __name__ == '__main__':
    example = RoseTree(rt)

    print("Part a:")
    print(example[[]])       # 'a'
    print(example[[0]])      # 'b'
    print(example[[1]])      # 'c'
    print(example[[1, 2]])   # 'f'

    print("\nPart b:")
    print([x for x in example])  # Depth-first traversal: ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

    # Additional testing examples
    print("\nAdditional tests:")
    single_node_tree = RoseTree(('z', []))
    print([x for x in single_node_tree])  # ['z']

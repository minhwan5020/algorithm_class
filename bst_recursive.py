class Node:
    def __init__(self,key):
        self.key=key
        self.left=self.right=None


class BST:
    def __init__(self):self.root=None

    def search(self,key):
        def visit(node):
            if node is None or node.key==key:return node
            return visit(node.left if key<node.key else node.right)
        return visit(self.root)

    def insert(self,key):
        def visit(node):
            if node is None:return Node(key)
            if key<node.key:node.left=visit(node.left)
            elif key>node.key:node.right=visit(node.right)
            return node
        self.root=visit(self.root)

    def delete(self,key):
        def visit(node,key):
            if node is None:return None
            if key<node.key:node.left=visit(node.left,key)
            elif key>node.key:node.right=visit(node.right,key)
            else:
                if node.left is None:return node.right
                if node.right is None:return node.left
                successor=node.right
                while successor.left is not None:successor=successor.left
                node.key=successor.key
                node.right=visit(node.right,successor.key)
            return node
        self.root=visit(self.root,key)

    def inorder(self):
        def visit(node):
            return visit(node.left)+[node.key]+visit(node.right) if node else []
        return visit(self.root)


if __name__ == '__main__':
    tree=BST()
    for key in [50,30,70,20,40,60,80]:tree.insert(key)
    print(tree.inorder())
    print(tree.search(60).key)
    for key in [20,30,50]:
        tree.delete(key)
        print(tree.inorder())

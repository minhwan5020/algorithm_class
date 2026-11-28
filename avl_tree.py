class Node:
    def __init__(self,key):
        self.key=key;self.left=self.right=None;self.height=1

def height(node):return node.height if node else 0

def update(node):
    node.height=1+max(height(node.left),height(node.right))

def rotate_right(root):
    child=root.left
    root.left=child.right
    child.right=root
    update(root);update(child)
    return child

def rotate_left(root):
    child=root.right
    root.right=child.left
    child.left=root
    update(root);update(child)
    return child

def balance(root):
    if root is None:return None
    update(root)
    factor=height(root.left)-height(root.right)
    if factor>1:
        if height(root.left.left)<height(root.left.right):root.left=rotate_left(root.left)
        return rotate_right(root)
    if factor < -1:
        if height(root.right.right)<height(root.right.left):root.right=rotate_right(root.right)
        return rotate_left(root)
    return root

class AVL:
    def __init__(self):self.root=None

    def insert(self,key):
        def visit(node):
            if node is None:return Node(key)
            if key<node.key:node.left=visit(node.left)
            elif key>node.key:node.right=visit(node.right)
            else:return node
            return balance(node)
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
                while successor.left:successor=successor.left
                node.key=successor.key
                node.right=visit(node.right,successor.key)
            return balance(node)
        self.root=visit(self.root,key)

    def inorder(self):
        def visit(node):return visit(node.left)+[node.key]+visit(node.right) if node else []
        return visit(self.root)

if __name__ == '__main__':
    for keys in [[30,20,10],[30,10,20],[10,30,20],[10,20,30]]:
        tree=AVL()
        for key in keys:tree.insert(key)
        print(tree.root.key,tree.inorder())

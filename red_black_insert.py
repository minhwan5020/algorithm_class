class Node:
    def __init__(self,key=None,color='B'):
        self.key,self.color=key,color
        self.left=self.right=self.parent=None

class RedBlackTree:
    def __init__(self):
        self.nil=Node()
        self.nil.left=self.nil.right=self.nil.parent=self.nil
        self.root=self.nil
        self.events=[]

    def rotate_left(self,root):
        child=root.right
        root.right=child.left
        if child.left is not self.nil:child.left.parent=root
        child.parent=root.parent
        if root.parent is self.nil:self.root=child
        elif root is root.parent.left:root.parent.left=child
        else:root.parent.right=child
        child.left=root;root.parent=child

    def rotate_right(self,root):
        child=root.left
        root.left=child.right
        if child.right is not self.nil:child.right.parent=root
        child.parent=root.parent
        if root.parent is self.nil:self.root=child
        elif root is root.parent.right:root.parent.right=child
        else:root.parent.left=child
        child.right=root;root.parent=child

    def insert(self,key):
        parent,node=self.nil,self.root
        while node is not self.nil:
            parent=node
            if key==node.key:return
            node=node.left if key<node.key else node.right
        new=Node(key,'R')
        new.left=new.right=self.nil;new.parent=parent
        if parent is self.nil:self.root=new
        elif key<parent.key:parent.left=new
        else:parent.right=new
        self.events=[]
        self.fix_tree(new)

    def fix_tree(self,node):
        while node.parent.color=='R':
            parent=node.parent;grandparent=parent.parent
            if parent is grandparent.left:
                uncle=grandparent.right
                if uncle.color=='R':
                    self.events.append('Case 1')
                    parent.color=uncle.color='B';grandparent.color='R';node=grandparent
                else:
                    if node is parent.right:
                        self.events.append('Case 2-1 LR')
                        node=parent;self.rotate_left(node)
                    self.events.append('Case 2-2 LL')
                    node.parent.color='B';node.parent.parent.color='R'
                    self.rotate_right(node.parent.parent)
            else:
                uncle=grandparent.left
                if uncle.color=='R':
                    self.events.append('Case 1')
                    parent.color=uncle.color='B';grandparent.color='R';node=grandparent
                else:
                    if node is parent.left:
                        self.events.append('Case 2-3 RL')
                        node=parent;self.rotate_right(node)
                    self.events.append('Case 2-4 RR')
                    node.parent.color='B';node.parent.parent.color='R'
                    self.rotate_left(node.parent.parent)
        self.root.color='B'

    def snapshot(self):
        def visit(node):
            if node is self.nil:return None
            return (node.key,node.color,visit(node.left),visit(node.right))
        return visit(self.root)

if __name__ == '__main__':
    tree=RedBlackTree()
    for key in [40,10,55,5,30,46,70,45,50]:tree.insert(key)
    tree.insert(42)
    print(tree.events)
    print(tree.snapshot())

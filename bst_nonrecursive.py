class Node:
    def __init__(self,key):
        self.key=key
        self.left=self.right=None


class BST:
    def __init__(self):self.root=None

    def search(self,key):
        node=self.root
        while node is not None:
            if key==node.key:return node
            node=node.left if key<node.key else node.right
        return None

    def insert(self,key):
        if self.root is None:
            self.root=Node(key)
            return
        node=self.root
        while True:
            if key<node.key:
                if node.left is None:
                    node.left=Node(key);return
                node=node.left
            elif key>node.key:
                if node.right is None:
                    node.right=Node(key);return
                node=node.right
            else:return

    def delete(self,key):
        parent,node=None,self.root
        while node is not None and node.key!=key:
            parent=node
            node=node.left if key<node.key else node.right
        if node is None:return
        if node.left is not None and node.right is not None:
            successor_parent,successor=node,node.right
            while successor.left is not None:
                successor_parent,successor=successor,successor.left
            node.key=successor.key
            parent,node=successor_parent,successor
        child=node.left if node.left is not None else node.right
        if parent is None:self.root=child
        elif parent.left is node:parent.left=child
        else:parent.right=child

    def inorder(self):
        result,stack=[],[]
        node=self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node);node=node.left
            node=stack.pop();result.append(node.key);node=node.right
        return result


if __name__ == '__main__':
    tree=BST()
    for key in [50,30,70,20,40,60,80]:tree.insert(key)
    print(tree.inorder())
    print(tree.search(60).key)
    for key in [20,30,50]:
        tree.delete(key)
        print(tree.inorder())

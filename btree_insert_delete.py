from bisect import bisect_left

class Node:
    def __init__(self,keys=None,children=None):
        self.keys=list(keys or [])
        self.children=list(children or [])

class BTree:
    def __init__(self,max_keys=4):
        if max_keys<3:raise ValueError('최대 key 수는 3 이상이어야 합니다.')
        self.max_keys=max_keys;self.min_keys=max_keys//2
        self.root=Node()

    def search(self,key):
        node=self.root
        while True:
            i=bisect_left(node.keys,key)
            if i<len(node.keys) and node.keys[i]==key:return node
            if not node.children:return None
            node=node.children[i]

    def _split(self,node):
        middle=len(node.keys)//2
        left=Node(node.keys[:middle],node.children[:middle+1] if node.children else [])
        right=Node(node.keys[middle+1:],node.children[middle+1:] if node.children else [])
        return node.keys[middle],left,right

    def _overflow(self,parent,index):
        node=parent.children[index]
                                  
        if index>0 and len(parent.children[index-1].keys)<self.max_keys:
            left=parent.children[index-1]
            left.keys.append(parent.keys[index-1])
            parent.keys[index-1]=node.keys.pop(0)
            if node.children:left.children.append(node.children.pop(0))
        elif index+1<len(parent.children) and len(parent.children[index+1].keys)<self.max_keys:
            right=parent.children[index+1]
            right.keys.insert(0,parent.keys[index])
            parent.keys[index]=node.keys.pop()
            if node.children:right.children.insert(0,node.children.pop())
        else:
            middle,left,right=self._split(node)
            parent.keys.insert(index,middle)
            parent.children[index:index+1]=[left,right]

    def insert(self,key):
        if self.search(key) is not None:return
        def visit(node):
            index=bisect_left(node.keys,key)
            if not node.children:node.keys.insert(index,key)
            else:
                visit(node.children[index])
                if len(node.children[index].keys)>self.max_keys:self._overflow(node,index)
        visit(self.root)
        if len(self.root.keys)>self.max_keys:
            middle,left,right=self._split(self.root)
            self.root=Node([middle],[left,right])

    def _underflow(self,parent,index):
        node=parent.children[index]
        if index>0 and len(parent.children[index-1].keys)>self.min_keys:
            left=parent.children[index-1]
            node.keys.insert(0,parent.keys[index-1])
            parent.keys[index-1]=left.keys.pop()
            if left.children:node.children.insert(0,left.children.pop())
        elif index+1<len(parent.children) and len(parent.children[index+1].keys)>self.min_keys:
            right=parent.children[index+1]
            node.keys.append(parent.keys[index])
            parent.keys[index]=right.keys.pop(0)
            if right.children:node.children.append(right.children.pop(0))
        else:
            join=index-1 if index>0 else index
            left,right=parent.children[join:join+2]
            left.keys.extend([parent.keys.pop(join)]+right.keys)
            left.children.extend(right.children)
            parent.children.pop(join+1)

    def delete(self,key):
        if self.search(key) is None:return
        def visit(node,target):
            index=bisect_left(node.keys,target)
            if not node.children:
                node.keys.pop(index);return
            if index<len(node.keys) and node.keys[index]==target:
                successor=node.children[index+1]
                while successor.children:successor=successor.children[0]
                replacement=successor.keys[0]
                node.keys[index]=replacement
                visit(node.children[index+1],replacement)
                child_index=index+1
            else:
                visit(node.children[index],target)
                child_index=index
            if len(node.children[child_index].keys)<self.min_keys:self._underflow(node,child_index)
        visit(self.root,key)
        if not self.root.keys and self.root.children:self.root=self.root.children[0]

    def levels(self):
        rows=[];current=[self.root]
        while current:
            rows.append([list(node.keys) for node in current])
            current=[child for node in current for child in node.children]
        return rows

if __name__ == '__main__':
    tree=BTree(4)
    for key in [7,4,55,43,67,62,60,56,57,10,20,30,40]:tree.insert(key)
    print(tree.levels())
    for key in [55,7,43]:tree.delete(key)
    print(tree.levels())

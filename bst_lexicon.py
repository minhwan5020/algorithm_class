class Entry:
    def __init__(self,word):
        self.word=word
        self.frequency=1
        self.left=self.right=None

class LexiconBST:
    def __init__(self):self.root=None

    def add(self,word):
        if self.root is None:
            self.root=Entry(word);return
        node=self.root
        while True:
            if word==node.word:
                node.frequency+=1;return
            if word<node.word:
                if node.left is None:
                    node.left=Entry(word)
                    return
                node=node.left
            else:
                if node.right is None:
                    node.right=Entry(word)
                    return
                node=node.right

    def items(self):
        stack=[];node=self.root;result=[]
        while stack or node:
            while node:stack.append(node);node=node.left
            node=stack.pop();result.append((node.word,node.frequency));node=node.right
        return result

if __name__ == '__main__':
    lexicon=LexiconBST()
    for word in ['the','coin','icon','the','coin','the']:lexicon.add(word)
    print(lexicon.items())

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# preorder morris traversal
def getPreorder(root):
    res = []
    curr = root

    while curr:
        if curr.left is None:
            res.append(curr.data)
            curr = curr.right
        else:
            prev = curr.left
            while prev.right is not None and prev.right is not curr:
                prev = prev.right
            
            if prev.right == curr:
                prev.right == None
                curr = curr.right
            else:
                res.append(curr.data)
                prev.right = curr
                curr = curr.left
    return res


# inorder morris traversal
def getInorder(root):
    res = []
    curr = root
    while curr:
        if curr.left is None:
            res.append(curr.data)
            curr = curr.right
        else:
            prev = curr.left
            while prev.right is not None and prev.right is not curr:
                prev = prev.right
            
            if prev.right is None:
                prev.right = curr
                curr = curr.left
            else:
                prev.right = None
                res.append(curr.data)
                curr = curr.right
    return res

if __name__ == "__main__":

    # Representation of input binary tree:
    #           1
    #          / \
    #         2   3
    #        / \  
    #       4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    res = getInorder(root)

    res2 = getPreorder(root)
    
    for data in res:
        print(data, end=" ")
    
    print("\n")
    
    for data in res2:
        print(data, end=" ")

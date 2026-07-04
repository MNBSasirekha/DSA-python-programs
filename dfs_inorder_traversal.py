def inorder_traversal(node):
    if node==None:
        return
    inorder_traversal(node.left)
    print(node.val)
    inorder_traversal(node.right)

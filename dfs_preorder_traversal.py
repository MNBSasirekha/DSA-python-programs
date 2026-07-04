def preorder_traversal(node):
    if node==None:
        return
    print(node.val)
    preorder_traversal(node.left)
    preorder_traversal(node.right)

preorder_traversal()
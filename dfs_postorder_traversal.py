def postorder_traversal(node):
    if node==None:
        return
    postorder_traversal(node.left)
    postorder_traversal(node.right)
    print(node.val)
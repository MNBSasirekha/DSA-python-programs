def height(node,count=0,max_height=0):
    if node is None:
        return
    height(node.left)
    count+=1
    max_height=max(count,max_height)
    height(node.right)

    return max_height

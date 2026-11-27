# Assessment 3.6: Algorithm - DFS Methods in Tree
**Name:** ALDRED GO

## Algorithm 1: Build the Binary Tree
1. START
2. Remove the space from the name to get the letters: A, L, D, R, E, D, G, O.
3. Create a node for each letter and store the nodes in a list (index 0 to 7).
4. For each node at index i:
   1. left child = node at index 2i + 1, if it exists.
   2. right child = node at index 2i + 2, if it exists.
5. The node at index 0 (A) is the root.
6. Return the root.

## Algorithm 2: Preorder (Root, Left, Right)
1. START with a node.
2. If the node is empty, return.
3. Visit (print) the node.
4. Preorder the left child.
5. Preorder the right child.
6. END

## Algorithm 3: Inorder (Left, Root, Right)
1. START with a node.
2. If the node is empty, return.
3. Inorder the left child.
4. Visit (print) the node.
5. Inorder the right child.
6. END

## Algorithm 4: Postorder (Left, Right, Root)
1. START with a node.
2. If the node is empty, return.
3. Postorder the left child.
4. Postorder the right child.
5. Visit (print) the node.
6. END

## Main Program
1. Build the tree from ALDRED GO.
2. Run Preorder, Inorder and Postorder on the root and print each result.
3. END

## Expected Output
- Preorder : A - L - R - O - E - D - D - G
- Inorder  : O - R - L - E - A - D - D - G
- Postorder: O - R - E - L - D - G - D - A

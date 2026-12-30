package com.jk.explore.problems.leetcode.p1008.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class BstFromPreorder {

    public TreeNode bstFromPreorder(int[] preorder) {
        TreeNode root = new TreeNode(preorder[0]);
        Deque<TreeNode> stack = new ArrayDeque<>(List.of(root));
        for (int i = 1; i < preorder.length; i++) {
            TreeNode node = new TreeNode(preorder[i]), parent = null;
            while (!stack.isEmpty() && stack.peek().val < node.val) parent = stack.pop();
            if (parent != null) parent.right = node;
            else stack.peek().left = node;
            stack.push(node);
        }
        return root;
    }
}

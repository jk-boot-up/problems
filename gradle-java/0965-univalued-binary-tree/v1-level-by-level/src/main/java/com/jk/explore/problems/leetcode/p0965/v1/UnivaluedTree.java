package com.jk.explore.problems.leetcode.p0965.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class UnivaluedTree {

    public boolean isUnivalTree(TreeNode root) {
        Deque<TreeNode> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val != root.val) return false;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return true;
    }
}

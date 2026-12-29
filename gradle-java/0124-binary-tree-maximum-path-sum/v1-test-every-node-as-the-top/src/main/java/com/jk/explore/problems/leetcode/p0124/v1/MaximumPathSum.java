package com.jk.explore.problems.leetcode.p0124.v1;

import java.util.*;

public class MaximumPathSum {

    public int maxPathSum(TreeNode root) {
        int best = root.val + Math.max(0, down(root.left)) + Math.max(0, down(root.right));
        if (root.left != null) best = Math.max(best, maxPathSum(root.left));
        if (root.right != null) best = Math.max(best, maxPathSum(root.right));
        return best;
    }

    private int down(TreeNode node) {
        if (node == null) return 0;
        return node.val + Math.max(0, Math.max(down(node.left), down(node.right)));
    }
}

package com.jk.explore.problems.leetcode.p1339.v1;

import java.util.*;

public class MaximumSplitProduct {

    private long best;

    public int maxProduct(TreeNode root) {
        best = 0;
        visit(root, sum(root));
        return (int) (best % 1_000_000_007);
    }

    private void visit(TreeNode node, long total) {
        if (node == null) return;
        long part = sum(node);
        best = Math.max(best, part * (total - part));
        visit(node.left, total);
        visit(node.right, total);
    }

    private long sum(TreeNode node) {
        return node == null ? 0 : node.val + sum(node.left) + sum(node.right);
    }
}

package com.jk.explore.problems.leetcode.p2265.v1;

import java.util.*;

public class AverageOfSubtree {

    public int averageOfSubtree(TreeNode root) {
        if (root == null) return 0;
        int own = root.val == sum(root) / size(root) ? 1 : 0;
        return own + averageOfSubtree(root.left) + averageOfSubtree(root.right);
    }

    private int sum(TreeNode node) {
        return node == null ? 0 : node.val + sum(node.left) + sum(node.right);
    }

    private int size(TreeNode node) {
        return node == null ? 0 : 1 + size(node.left) + size(node.right);
    }
}

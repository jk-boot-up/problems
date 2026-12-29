package com.jk.explore.problems.leetcode.p1372.v1;

import java.util.*;

public class LongestZigZag {

    public int longestZigZag(TreeNode root) {
        if (root == null) return 0;
        int here = Math.max(walk(root, true), walk(root, false));
        return Math.max(here, Math.max(longestZigZag(root.left), longestZigZag(root.right)));
    }

    private int walk(TreeNode node, boolean left) {
        int steps = -1;
        for (; node != null; left = !left, steps++) node = left ? node.left : node.right;
        return steps;
    }
}

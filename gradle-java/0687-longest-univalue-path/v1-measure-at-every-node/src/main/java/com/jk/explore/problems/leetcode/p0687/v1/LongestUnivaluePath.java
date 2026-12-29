package com.jk.explore.problems.leetcode.p0687.v1;

import java.util.*;

public class LongestUnivaluePath {

    public int longestUnivaluePath(TreeNode root) {
        if (root == null) return 0;
        int here = arm(root.left, root.val) + arm(root.right, root.val);
        return Math.max(here, Math.max(longestUnivaluePath(root.left), longestUnivaluePath(root.right)));
    }

    private int arm(TreeNode node, int value) {
        if (node == null || node.val != value) return 0;
        return 1 + Math.max(arm(node.left, value), arm(node.right, value));
    }
}

package com.jk.explore.problems.leetcode.p2385.v2;

import java.util.*;

public class TreeInfectionTime {

    private int minutes;

    public int amountOfTime(TreeNode root, int start) {
        minutes = 0;
        walk(root, start);
        return minutes;
    }

    /** Depth of a subtree without the start (0 for null); otherwise -(distance to the start + 1). */
    private int walk(TreeNode node, int start) {
        if (node == null) return 0;
        int l = walk(node.left, start), r = walk(node.right, start);
        if (node.val == start) {
            minutes = Math.max(l, r);
            return -1;
        }
        if (l >= 0 && r >= 0) return Math.max(l, r) + 1;
        int distance = -Math.min(l, r), other = Math.max(l, r);
        minutes = Math.max(minutes, distance + other);
        return -(distance + 1);
    }
}

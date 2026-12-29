package com.jk.explore.problems.leetcode.p0513.v2;

import java.util.*;

public class BottomLeftValue {

    private int deepest, value;

    public int findBottomLeftValue(TreeNode root) {
        deepest = 0;
        visit(root, 1);
        return value;
    }

    private void visit(TreeNode node, int depth) {
        if (node == null) return;
        if (depth > deepest) {
            deepest = depth;
            value = node.val;
        }
        visit(node.left, depth + 1);
        visit(node.right, depth + 1);
    }
}

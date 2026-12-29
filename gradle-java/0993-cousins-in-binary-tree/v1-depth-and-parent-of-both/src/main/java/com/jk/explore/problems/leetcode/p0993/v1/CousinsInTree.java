package com.jk.explore.problems.leetcode.p0993.v1;

import java.util.*;

public class CousinsInTree {

    private TreeNode parentX, parentY;
    private int depthX, depthY;

    public boolean isCousins(TreeNode root, int x, int y) {
        search(root, null, 0, x, y);
        return depthX == depthY && parentX != parentY;
    }

    private void search(TreeNode node, TreeNode parent, int depth, int x, int y) {
        if (node == null) return;
        if (node.val == x) {
            parentX = parent;
            depthX = depth;
        }
        if (node.val == y) {
            parentY = parent;
            depthY = depth;
        }
        search(node.left, node, depth + 1, x, y);
        search(node.right, node, depth + 1, x, y);
    }
}

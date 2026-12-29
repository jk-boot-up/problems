package com.jk.explore.problems.leetcode.p1325.v1;

import java.util.*;

public class DeleteLeavesWithValue {

    private boolean changed;

    public TreeNode removeLeafNodes(TreeNode root, int target) {
        do {
            changed = false;
            root = pass(root, target);
        } while (changed);
        return root;
    }

    private TreeNode pass(TreeNode node, int target) {
        if (node == null) return null;
        if (node.left == null && node.right == null && node.val == target) {
            changed = true;
            return null;
        }
        node.left = pass(node.left, target);
        node.right = pass(node.right, target);
        return node;
    }
}

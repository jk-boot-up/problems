package com.jk.explore.problems.leetcode.p0958.v1;

import java.util.*;

public class CompleteTree {

    public boolean isCompleteTree(TreeNode root) {
        return fits(root, 1, size(root));
    }

    private boolean fits(TreeNode node, int place, int size) {
        if (node == null) return true;
        return place <= size && fits(node.left, 2 * place, size) && fits(node.right, 2 * place + 1, size);
    }

    private int size(TreeNode node) {
        return node == null ? 0 : 1 + size(node.left) + size(node.right);
    }
}

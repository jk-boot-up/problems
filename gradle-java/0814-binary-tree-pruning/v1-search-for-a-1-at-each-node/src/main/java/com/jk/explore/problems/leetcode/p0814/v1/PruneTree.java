package com.jk.explore.problems.leetcode.p0814.v1;

import java.util.*;

public class PruneTree {

    public TreeNode pruneTree(TreeNode root) {
        if (!containsOne(root)) return null;
        root.left = pruneTree(root.left);
        root.right = pruneTree(root.right);
        return root;
    }

    private boolean containsOne(TreeNode node) {
        return node != null && (node.val == 1 || containsOne(node.left) || containsOne(node.right));
    }
}

package com.jk.explore.problems.leetcode.p0965.v2;

import java.util.*;

public class UnivaluedTree {

    public boolean isUnivalTree(TreeNode root) {
        return all(root, root.val);
    }

    private boolean all(TreeNode node, int value) {
        return node == null || node.val == value && all(node.left, value) && all(node.right, value);
    }
}

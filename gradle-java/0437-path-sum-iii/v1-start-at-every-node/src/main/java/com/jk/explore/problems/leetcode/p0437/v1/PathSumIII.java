package com.jk.explore.problems.leetcode.p0437.v1;

import java.util.*;

public class PathSumIII {

    public int pathSum(TreeNode root, int targetSum) {
        if (root == null) return 0;
        return from(root, targetSum) + pathSum(root.left, targetSum) + pathSum(root.right, targetSum);
    }

    private int from(TreeNode node, long left) {
        if (node == null) return 0;
        left -= node.val;
        return (left == 0 ? 1 : 0) + from(node.left, left) + from(node.right, left);
    }
}

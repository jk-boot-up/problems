package com.jk.explore.problems.leetcode.p0979.v1;

import java.util.*;

public class DistributeCoins {

    public int distributeCoins(TreeNode root) {
        if (root == null) return 0;
        return Math.abs(balance(root)) + distributeCoins(root.left) + distributeCoins(root.right);
    }

    private int balance(TreeNode node) {
        return node == null ? 0 : node.val - 1 + balance(node.left) + balance(node.right);
    }
}

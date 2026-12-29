package com.jk.explore.problems.leetcode.p1382.v1;

import java.util.*;

public class BalanceTree {

    public TreeNode balanceBST(TreeNode root) {
        TreeNode top = new TreeNode(0);
        top.right = root;
        int size = 0;
        for (TreeNode tail = top; tail.right != null; ) {
            TreeNode node = tail.right, left = node.left;
            if (left == null) {
                tail = node;
                size++;
            } else {
                node.left = left.right; // rotate right
                left.right = node;
                tail.right = left;
            }
        }
        int full = Integer.highestOneBit(size + 1) - 1; // largest perfect tree
        fold(top, size - full);
        for (int count = full / 2; count > 0; count /= 2) fold(top, count);
        return top.right;
    }

    private void fold(TreeNode top, int count) {
        TreeNode above = top;
        for (int i = 0; i < count; i++) {
            TreeNode node = above.right, next = node.right;
            node.right = next.left; // rotate left
            next.left = node;
            above.right = next;
            above = next;
        }
    }
}

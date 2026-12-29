package com.jk.explore.problems.leetcode.p0669.v2;

import java.util.*;

public class TrimBST {

    public TreeNode trimBST(TreeNode root, int low, int high) {
        while (root != null && (root.val < low || root.val > high)) root = root.val < low ? root.right : root.left;
        for (TreeNode node = root; node != null; node = node.left)
            while (node.left != null && node.left.val < low) node.left = node.left.right;
        for (TreeNode node = root; node != null; node = node.right)
            while (node.right != null && node.right.val > high) node.right = node.right.left;
        return root;
    }
}

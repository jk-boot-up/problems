package com.jk.explore.problems.leetcode.p1008.v1;

import java.util.*;

public class BstFromPreorder {

    public TreeNode bstFromPreorder(int[] preorder) {
        TreeNode root = new TreeNode(preorder[0]);
        for (int i = 1; i < preorder.length; i++) {
            TreeNode at = root, node = new TreeNode(preorder[i]);
            while (true) {
                if (node.val < at.val) {
                    if (at.left == null) {
                        at.left = node;
                        break;
                    }
                    at = at.left;
                } else {
                    if (at.right == null) {
                        at.right = node;
                        break;
                    }
                    at = at.right;
                }
            }
        }
        return root;
    }
}

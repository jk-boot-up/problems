package com.jk.explore.problems.leetcode.p0106.v1;

import java.util.Arrays;

public class BuildTreeInPost {

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        int n = inorder.length;
        if (n == 0) return null;
        TreeNode root = new TreeNode(postorder[n - 1]);
        int i = 0;
        while (inorder[i] != root.val) i++;
        root.left = buildTree(Arrays.copyOfRange(inorder, 0, i), Arrays.copyOfRange(postorder, 0, i));
        root.right = buildTree(Arrays.copyOfRange(inorder, i + 1, n), Arrays.copyOfRange(postorder, i, n - 1));
        return root;
    }
}

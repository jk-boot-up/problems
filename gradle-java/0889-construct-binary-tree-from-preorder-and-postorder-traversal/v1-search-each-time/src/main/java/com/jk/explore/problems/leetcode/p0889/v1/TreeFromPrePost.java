package com.jk.explore.problems.leetcode.p0889.v1;

import java.util.Arrays;

public class TreeFromPrePost {

    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        int n = preorder.length;
        if (n == 0) return null;
        TreeNode root = new TreeNode(preorder[0]);
        if (n == 1) return root;
        int left = 1;
        while (postorder[left - 1] != preorder[1]) left++;
        root.left = constructFromPrePost(Arrays.copyOfRange(preorder, 1, left + 1), Arrays.copyOfRange(postorder, 0, left));
        root.right = constructFromPrePost(Arrays.copyOfRange(preorder, left + 1, n), Arrays.copyOfRange(postorder, left, n - 1));
        return root;
    }
}

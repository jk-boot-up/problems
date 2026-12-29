package com.jk.explore.problems.leetcode.p0889.v2;

import java.util.*;

public class TreeFromPrePost {

    private int[] preorder, place;

    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        this.preorder = preorder;
        place = new int[preorder.length + 1];
        for (int i = 0; i < postorder.length; i++) place[postorder[i]] = i;
        return build(0, 0, preorder.length);
    }

    private TreeNode build(int pre, int post, int size) {
        if (size == 0) return null;
        TreeNode root = new TreeNode(preorder[pre]);
        if (size == 1) return root;
        int left = place[preorder[pre + 1]] - post + 1;
        root.left = build(pre + 1, post, left);
        root.right = build(pre + 1 + left, post + left, size - 1 - left);
        return root;
    }
}

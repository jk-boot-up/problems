package com.jk.explore.problems.leetcode.p0700.v1;

import java.util.*;

public class SearchInBST {

    public TreeNode searchBST(TreeNode root, int val) {
        if (root == null || root.val == val) return root;
        return searchBST(val < root.val ? root.left : root.right, val);
    }
}

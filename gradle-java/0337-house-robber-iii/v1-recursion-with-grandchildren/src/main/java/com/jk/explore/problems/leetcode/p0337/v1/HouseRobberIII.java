package com.jk.explore.problems.leetcode.p0337.v1;

import java.util.*;

public class HouseRobberIII {

    public int rob(TreeNode root) {
        if (root == null) return 0;
        int with = root.val;
        if (root.left != null) with += rob(root.left.left) + rob(root.left.right);
        if (root.right != null) with += rob(root.right.left) + rob(root.right.right);
        return Math.max(with, rob(root.left) + rob(root.right));
    }
}

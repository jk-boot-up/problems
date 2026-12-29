package com.jk.explore.problems.leetcode.p0111.v1;

import java.util.*;

public class MinimumDepth {

    public int minDepth(TreeNode root) {
        if (root == null) return 0;
        int left = minDepth(root.left), right = minDepth(root.right);
        if (left == 0 || right == 0) return 1 + left + right;
        return 1 + Math.min(left, right);
    }
}

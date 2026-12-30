package com.jk.explore.problems.leetcode.p1339.v2;

import java.util.ArrayList;
import java.util.List;

public class MaximumSplitProduct {

    public int maxProduct(TreeNode root) {
        List<Integer> sums = new ArrayList<>();
        long total = sum(root, sums), best = 0;
        for (int part : sums) best = Math.max(best, part * (total - part));
        return (int) (best % 1_000_000_007);
    }

    private int sum(TreeNode node, List<Integer> sums) {
        if (node == null) return 0;
        int s = node.val + sum(node.left, sums) + sum(node.right, sums);
        sums.add(s);
        return s;
    }
}

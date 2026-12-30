package com.jk.explore.problems.leetcode.p1161.v2;

import java.util.ArrayList;
import java.util.List;

public class MaximumLevelSum {

    public int maxLevelSum(TreeNode root) {
        List<Integer> sums = new ArrayList<>();
        visit(root, 0, sums);
        int best = 0;
        for (int i = 1; i < sums.size(); i++) if (sums.get(i) > sums.get(best)) best = i;
        return best + 1;
    }

    private void visit(TreeNode node, int depth, List<Integer> sums) {
        if (node == null) return;
        if (depth == sums.size()) sums.add(0);
        sums.set(depth, sums.get(depth) + node.val);
        visit(node.left, depth + 1, sums);
        visit(node.right, depth + 1, sums);
    }
}

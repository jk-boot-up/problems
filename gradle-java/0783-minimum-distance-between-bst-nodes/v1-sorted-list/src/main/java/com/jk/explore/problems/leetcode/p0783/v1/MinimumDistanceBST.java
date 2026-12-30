package com.jk.explore.problems.leetcode.p0783.v1;

import java.util.ArrayList;
import java.util.List;

public class MinimumDistanceBST {

    public int minDiffInBST(TreeNode root) {
        List<Integer> values = new ArrayList<>();
        collect(root, values);
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < values.size(); i++) best = Math.min(best, values.get(i) - values.get(i - 1));
        return best;
    }

    private void collect(TreeNode node, List<Integer> values) {
        if (node == null) return;
        collect(node.left, values);
        values.add(node.val);
        collect(node.right, values);
    }
}

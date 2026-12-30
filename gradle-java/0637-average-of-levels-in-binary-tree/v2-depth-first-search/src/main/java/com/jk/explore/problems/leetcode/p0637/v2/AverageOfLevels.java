package com.jk.explore.problems.leetcode.p0637.v2;

import java.util.ArrayList;
import java.util.List;

public class AverageOfLevels {

    public List<Double> averageOfLevels(TreeNode root) {
        List<double[]> levels = new ArrayList<>();
        visit(root, 0, levels);
        List<Double> out = new ArrayList<>();
        for (double[] level : levels) out.add(level[0] / level[1]);
        return out;
    }

    private void visit(TreeNode node, int depth, List<double[]> levels) {
        if (node == null) return;
        if (depth == levels.size()) levels.add(new double[2]);
        levels.get(depth)[0] += node.val;
        levels.get(depth)[1]++;
        visit(node.left, depth + 1, levels);
        visit(node.right, depth + 1, levels);
    }
}

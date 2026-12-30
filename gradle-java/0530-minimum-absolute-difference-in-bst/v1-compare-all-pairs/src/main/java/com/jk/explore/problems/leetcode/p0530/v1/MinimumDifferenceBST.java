package com.jk.explore.problems.leetcode.p0530.v1;

import java.util.List;
import java.util.Objects;

public class MinimumDifferenceBST {

    public int getMinimumDifference(TreeNode root) {
        List<Integer> values = TreeNode.toList(root);
        values.removeIf(Objects::isNull);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < values.size(); i++)
            for (int j = i + 1; j < values.size(); j++) best = Math.min(best, Math.abs(values.get(i) - values.get(j)));
        return best;
    }
}

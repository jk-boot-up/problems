package com.jk.explore.problems.leetcode.p0515.v2;

import java.util.ArrayList;
import java.util.List;

public class LargestValuePerRow {

    public List<Integer> largestValues(TreeNode root) {
        List<Integer> largest = new ArrayList<>();
        visit(root, 0, largest);
        return largest;
    }

    private void visit(TreeNode node, int depth, List<Integer> largest) {
        if (node == null) return;
        if (depth == largest.size()) largest.add(node.val);
        else largest.set(depth, Math.max(largest.get(depth), node.val));
        visit(node.left, depth + 1, largest);
        visit(node.right, depth + 1, largest);
    }
}

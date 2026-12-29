package com.jk.explore.problems.leetcode.p1382.v2;

import java.util.*;

public class BalanceTree {

    public TreeNode balanceBST(TreeNode root) {
        List<TreeNode> sorted = new ArrayList<>();
        collect(root, sorted);
        return build(sorted, 0, sorted.size() - 1);
    }

    private void collect(TreeNode node, List<TreeNode> sorted) {
        if (node == null) return;
        collect(node.left, sorted);
        sorted.add(node);
        collect(node.right, sorted);
    }

    private TreeNode build(List<TreeNode> sorted, int from, int to) {
        if (from > to) return null;
        int mid = (from + to) / 2;
        TreeNode root = sorted.get(mid);
        root.left = build(sorted, from, mid - 1);
        root.right = build(sorted, mid + 1, to);
        return root;
    }
}

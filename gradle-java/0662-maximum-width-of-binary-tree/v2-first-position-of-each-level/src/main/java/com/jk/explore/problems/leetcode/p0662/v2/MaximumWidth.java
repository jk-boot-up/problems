package com.jk.explore.problems.leetcode.p0662.v2;

import java.util.ArrayList;
import java.util.List;

public class MaximumWidth {

    private List<Long> first;
    private long widest;

    public int widthOfBinaryTree(TreeNode root) {
        first = new ArrayList<>();
        widest = 0;
        visit(root, 0, 0);
        return (int) widest;
    }

    private void visit(TreeNode node, int depth, long position) {
        if (node == null) return;
        if (depth == first.size()) first.add(position);
        long offset = position - first.get(depth);
        widest = Math.max(widest, offset + 1);
        visit(node.left, depth + 1, 2 * position);
        visit(node.right, depth + 1, 2 * position + 1);
    }
}

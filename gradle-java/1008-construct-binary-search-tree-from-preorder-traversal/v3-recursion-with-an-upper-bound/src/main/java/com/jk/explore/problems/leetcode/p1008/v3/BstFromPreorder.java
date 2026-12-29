package com.jk.explore.problems.leetcode.p1008.v3;

import java.util.*;

public class BstFromPreorder {

    private int next;

    public TreeNode bstFromPreorder(int[] preorder) {
        next = 0;
        return build(preorder, Integer.MAX_VALUE);
    }

    private TreeNode build(int[] values, int bound) {
        if (next == values.length || values[next] > bound) return null;
        TreeNode node = new TreeNode(values[next++]);
        node.left = build(values, node.val);
        node.right = build(values, bound);
        return node;
    }
}

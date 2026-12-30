package com.jk.explore.problems.leetcode.p0450.v1;

import java.util.ArrayList;
import java.util.List;

public class DeleteNodeInBST {

    public TreeNode deleteNode(TreeNode root, int key) {
        List<Integer> values = new ArrayList<>();
        collect(root, key, values);
        return build(values, 0, values.size());
    }

    private void collect(TreeNode node, int key, List<Integer> values) {
        if (node == null) return;
        collect(node.left, key, values);
        if (node.val != key) values.add(node.val);
        collect(node.right, key, values);
    }

    private TreeNode build(List<Integer> values, int from, int end) {
        if (from == end) return null;
        int middle = (from + end) >>> 1;
        TreeNode node = new TreeNode(values.get(middle));
        node.left = build(values, from, middle);
        node.right = build(values, middle + 1, end);
        return node;
    }
}

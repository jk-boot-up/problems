package com.jk.explore.problems.leetcode.p0113.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class PathSumII {

    private record Way(TreeNode node, int left, List<Integer> values) { }

    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        List<List<Integer>> out = new ArrayList<>();
        Deque<Way> queue = new ArrayDeque<>();
        add(queue, root, targetSum, List.of());
        while (!queue.isEmpty()) {
            Way way = queue.poll();
            TreeNode node = way.node();
            if (node.left == null && node.right == null && way.left() == 0) out.add(way.values());
            add(queue, node.left, way.left(), way.values());
            add(queue, node.right, way.left(), way.values());
        }
        return out;
    }

    private void add(Deque<Way> queue, TreeNode node, int left, List<Integer> before) {
        if (node == null) return;
        List<Integer> values = new ArrayList<>(before);
        values.add(node.val);
        queue.add(new Way(node, left - node.val, values));
    }
}

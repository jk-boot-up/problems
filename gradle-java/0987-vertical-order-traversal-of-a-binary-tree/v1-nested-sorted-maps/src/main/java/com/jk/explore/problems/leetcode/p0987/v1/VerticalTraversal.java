package com.jk.explore.problems.leetcode.p0987.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;
import java.util.TreeMap;

public class VerticalTraversal {

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        TreeMap<Integer, TreeMap<Integer, PriorityQueue<Integer>>> columns = new TreeMap<>();
        fill(root, 0, 0, columns);
        List<List<Integer>> out = new ArrayList<>();
        for (TreeMap<Integer, PriorityQueue<Integer>> rows : columns.values()) {
            List<Integer> column = new ArrayList<>();
            for (PriorityQueue<Integer> cell : rows.values()) while (!cell.isEmpty()) column.add(cell.poll());
            out.add(column);
        }
        return out;
    }

    private void fill(TreeNode n, int row, int col, TreeMap<Integer, TreeMap<Integer, PriorityQueue<Integer>>> columns) {
        if (n == null) return;
        columns.computeIfAbsent(col, k -> new TreeMap<>()).computeIfAbsent(row, k -> new PriorityQueue<>()).add(n.val);
        fill(n.left, row + 1, col - 1, columns);
        fill(n.right, row + 1, col + 1, columns);
    }
}

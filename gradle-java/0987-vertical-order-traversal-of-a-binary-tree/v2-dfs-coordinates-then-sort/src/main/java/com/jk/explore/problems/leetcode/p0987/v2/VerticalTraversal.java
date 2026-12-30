package com.jk.explore.problems.leetcode.p0987.v2;

import java.util.ArrayList;
import java.util.List;

public class VerticalTraversal {

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        List<int[]> cells = new ArrayList<>();
        collect(root, 0, 0, cells);
        cells.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2]));
        List<List<Integer>> columns = new ArrayList<>();
        int col = Integer.MIN_VALUE;
        for (int[] c : cells) {
            if (c[0] != col) {
                col = c[0];
                columns.add(new ArrayList<>());
            }
            columns.getLast().add(c[2]);
        }
        return columns;
    }

    private void collect(TreeNode node, int row, int col, List<int[]> cells) {
        if (node == null) return;
        cells.add(new int[]{col, row, node.val});
        collect(node.left, row + 1, col - 1, cells);
        collect(node.right, row + 1, col + 1, cells);
    }
}

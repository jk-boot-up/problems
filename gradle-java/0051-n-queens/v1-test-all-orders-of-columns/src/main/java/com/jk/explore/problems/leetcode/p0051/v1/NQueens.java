package com.jk.explore.problems.leetcode.p0051.v1;

import java.util.ArrayList;
import java.util.List;

public class NQueens {

    public List<List<String>> solveNQueens(int n) {
        List<List<String>> out = new ArrayList<>();
        place(0, new int[n], new boolean[n], out);
        return out;
    }

    private void place(int row, int[] column, boolean[] used, List<List<String>> out) {
        int n = column.length;
        if (row == n) {
            if (peaceful(column)) out.add(board(column));
            return;
        }
        for (int c = 0; c < n; c++) {
            if (used[c]) continue;
            used[c] = true;
            column[row] = c;
            place(row + 1, column, used, out);
            used[c] = false;
        }
    }

    private boolean peaceful(int[] column) {
        for (int a = 0; a < column.length; a++)
            for (int b = a + 1; b < column.length; b++)
                if (b - a == Math.abs(column[a] - column[b])) return false;
        return true;
    }

    private List<String> board(int[] column) {
        List<String> rows = new ArrayList<>();
        for (int c : column) rows.add(".".repeat(c) + "Q" + ".".repeat(column.length - c - 1));
        return rows;
    }
}

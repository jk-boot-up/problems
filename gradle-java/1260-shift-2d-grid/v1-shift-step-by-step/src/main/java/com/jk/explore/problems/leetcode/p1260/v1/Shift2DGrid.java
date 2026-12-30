package com.jk.explore.problems.leetcode.p1260.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Shift2DGrid {

    public List<List<Integer>> shiftGrid(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        while (k-- > 0) {
            int carried = grid[m - 1][n - 1];
            for (int[] row : grid) {
                for (int c = 0; c < n; c++) {
                    int old = row[c];
                    row[c] = carried;
                    carried = old;
                }
            }
        }
        List<List<Integer>> out = new ArrayList<>();
        for (int[] row : grid) out.add(Arrays.stream(row).boxed().toList());
        return out;
    }
}

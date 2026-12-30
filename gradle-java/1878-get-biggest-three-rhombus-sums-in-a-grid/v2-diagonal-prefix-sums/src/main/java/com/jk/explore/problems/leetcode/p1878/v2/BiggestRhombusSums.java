package com.jk.explore.problems.leetcode.p1878.v2;

import java.util.TreeSet;

public class BiggestRhombusSums {

    public int[] getBiggestThree(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] down = new int[m + 1][n + 2], up = new int[m + 1][n + 2];
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                down[r][c] = down[r - 1][c - 1] + grid[r - 1][c - 1];
                up[r][c] = up[r - 1][c + 1] + grid[r - 1][c - 1];
            }
        }
        TreeSet<Integer> best = new TreeSet<>();
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                add(best, grid[r - 1][c - 1]);
                for (int s = 1; s < Math.min(Math.min(r, m - r + 1), Math.min(c, n - c + 1)); s++) {
                    int sum = down[r][c + s] - down[r - s][c]       // top to right, without the top
                            + down[r + s][c] - down[r][c - s]       // left to bottom, without the left
                            + up[r][c - s] - up[r - s][c]           // top to left, without the top
                            + up[r + s][c] - up[r][c + s]           // right to bottom, without the right
                            + grid[r - s - 1][c - 1] - grid[r + s - 1][c - 1];
                    add(best, sum);
                }
            }
        }
        return best.descendingSet().stream().mapToInt(Integer::intValue).toArray();
    }

    private void add(TreeSet<Integer> best, int sum) {
        best.add(sum);
        if (best.size() > 3) best.pollFirst();
    }
}

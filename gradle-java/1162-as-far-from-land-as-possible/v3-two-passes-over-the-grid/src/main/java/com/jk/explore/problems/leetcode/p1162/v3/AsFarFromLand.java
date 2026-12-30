package com.jk.explore.problems.leetcode.p1162.v3;

import java.util.Arrays;

public class AsFarFromLand {

    public int maxDistance(int[][] grid) {
        int n = grid.length, far = 2 * n, best = 0;
        int[][] d = new int[n + 2][n + 2];
        for (int[] row : d) Arrays.fill(row, far);
        for (int r = 1; r <= n; r++)
            for (int c = 1; c <= n; c++) d[r][c] = grid[r - 1][c - 1] == 1 ? 0 : 1 + Math.min(d[r - 1][c], d[r][c - 1]);
        for (int r = n; r >= 1; r--) {
            for (int c = n; c >= 1; c--) {
                d[r][c] = Math.min(d[r][c], 1 + Math.min(d[r + 1][c], d[r][c + 1]));
                best = Math.max(best, d[r][c]);
            }
        }
        return best == 0 || best >= far ? -1 : best;
    }
}
